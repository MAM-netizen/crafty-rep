import Cocoa
import CoreGraphics

let args = CommandLine.arguments
guard args.count >= 5,
      let w = Int(args[2]),
      let h = Int(args[3]),
      let offset = Double(args[4]) else {
    fputs("Usage: diecut_contour <artwork.svg> <w> <h> <offsetPx>\n", stderr)
    exit(1)
}

guard let image = NSImage(contentsOf: URL(fileURLWithPath: args[1])) else {
    fputs("Failed to load SVG\n", stderr)
    exit(2)
}

let cs = CGColorSpaceCreateDeviceRGB()
var pixels = [UInt8](repeating: 0, count: w * h * 4)
pixels.withUnsafeMutableBytes { ptr in
    guard let ctx = CGContext(
        data: ptr.baseAddress,
        width: w,
        height: h,
        bitsPerComponent: 8,
        bytesPerRow: w * 4,
        space: cs,
        bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue
    ) else { exit(3) }
    let nsCtx = NSGraphicsContext(cgContext: ctx, flipped: false)
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = nsCtx
    image.draw(in: NSRect(x: 0, y: 0, width: w, height: h),
               from: NSRect(origin: .zero, size: image.size),
               operation: .sourceOver,
               fraction: 1.0)
    NSGraphicsContext.restoreGraphicsState()
}

var mask = [Bool](repeating: false, count: w * h)
for i in 0..<(w * h) {
    if pixels[i * 4 + 3] > 20 { mask[i] = true }
}

let inf = 1e9
var dt = [Double](repeating: inf, count: w * h)
for i in 0..<(w * h) { if mask[i] { dt[i] = 0.0 } }

func edt1d(_ f: [Double], _ n: Int) -> [Double] {
    var d = [Double](repeating: 0, count: n)
    var v = [Int](repeating: 0, count: n)
    var z = [Double](repeating: 0, count: n + 1)
    var k = 0
    v[0] = 0; z[0] = -inf; z[1] = inf
    for q in 1..<n {
        var s = ((f[q] + Double(q * q)) - (f[v[k]] + Double(v[k] * v[k]))) / Double(2 * q - 2 * v[k])
        while s <= z[k] {
            k -= 1
            s = ((f[q] + Double(q * q)) - (f[v[k]] + Double(v[k] * v[k]))) / Double(2 * q - 2 * v[k])
        }
        k += 1; v[k] = q; z[k] = s; z[k + 1] = inf
    }
    k = 0
    for q in 0..<n {
        while z[k + 1] < Double(q) { k += 1 }
        let dx = Double(q - v[k])
        d[q] = dx * dx + f[v[k]]
    }
    return d
}

var colBuf = [Double](repeating: 0, count: h)
for x in 0..<w {
    for y in 0..<h { colBuf[y] = dt[y * w + x] }
    let res = edt1d(colBuf, h)
    for y in 0..<h { dt[y * w + x] = res[y] }
}
var rowBuf = [Double](repeating: 0, count: w)
for y in 0..<h {
    let base = y * w
    for x in 0..<w { rowBuf[x] = dt[base + x] }
    let res = edt1d(rowBuf, w)
    for x in 0..<w { dt[base + x] = res[x] }
}

var dilated = [Bool](repeating: false, count: w * h)
let r2 = offset * offset
for i in 0..<(w * h) { dilated[i] = dt[i] <= r2 }

var outside = [Bool](repeating: false, count: w * h)
var queue = [Int]()
queue.reserveCapacity(w * h / 4)
func enqueue(_ x: Int, _ y: Int) {
    let idx = y * w + x
    if !dilated[idx] && !outside[idx] {
        outside[idx] = true
        queue.append(idx)
    }
}
for x in 0..<w { enqueue(x, 0); enqueue(x, h - 1) }
for y in 0..<h { enqueue(0, y); enqueue(w - 1, y) }
var head = 0
while head < queue.count {
    let idx = queue[head]; head += 1
    let x = idx % w, y = idx / w
    if x > 0 { enqueue(x - 1, y) }
    if x + 1 < w { enqueue(x + 1, y) }
    if y > 0 { enqueue(x, y - 1) }
    if y + 1 < h { enqueue(x, y + 1) }
}

var filled = [Bool](repeating: false, count: w * h)
for i in 0..<(w * h) { filled[i] = !outside[i] }

// Compute smooth signed-ish field via 5x5 Gaussian-like box blur (2 passes of 3x3)
var field = [Double](repeating: 0.0, count: w * h)
for i in 0..<(w * h) { field[i] = filled[i] ? 1.0 : 0.0 }
for _ in 0..<3 {
    var next = [Double](repeating: 0.0, count: w * h)
    for y in 1..<(h - 1) {
        for x in 1..<(w - 1) {
            var sum = 0.0
            for dy in -1...1 {
                for dx in -1...1 { sum += field[(y + dy) * w + (x + dx)] }
            }
            next[y * w + x] = sum / 9.0
        }
    }
    field = next
}

struct Pt { let x: Double; let y: Double }
func quantKey(_ x: Double, _ y: Double) -> Int64 {
    let ix = Int64((x * 100.0).rounded())
    let iy = Int64((y * 100.0).rounded())
    return (ix << 32) ^ (iy & 0xffffffff)
}

var adj = [Int64: [(Int64, Pt, Pt)]]()
let iso = 0.5
func interp(_ x1: Double, _ y1: Double, _ v1: Double, _ x2: Double, _ y2: Double, _ v2: Double) -> Pt {
    let denom = v2 - v1
    if abs(denom) < 1e-9 { return Pt(x: (x1 + x2) * 0.5, y: (y1 + y2) * 0.5) }
    let t = max(0.0, min(1.0, (iso - v1) / denom))
    return Pt(x: x1 + t * (x2 - x1), y: y1 + t * (y2 - y1))
}
func addSeg(_ a: Pt, _ b: Pt) {
    let ka = quantKey(a.x, a.y), kb = quantKey(b.x, b.y)
    if ka == kb { return }
    adj[ka, default: []].append((kb, a, b))
}

for y in 0..<(h - 1) {
    for x in 0..<(w - 1) {
        let v0 = field[y * w + x], v1 = field[y * w + x + 1]
        let v2 = field[(y + 1) * w + x + 1], v3 = field[(y + 1) * w + x]
        var idx = 0
        if v0 >= iso { idx |= 8 }; if v1 >= iso { idx |= 4 }
        if v2 >= iso { idx |= 2 }; if v3 >= iso { idx |= 1 }
        if idx == 0 || idx == 15 { continue }
        let fx = Double(x), fy = Double(y)
        let top = interp(fx, fy, v0, fx + 1, fy, v1)
        let right = interp(fx + 1, fy, v1, fx + 1, fy + 1, v2)
        let bottom = interp(fx, fy + 1, v3, fx + 1, fy + 1, v2)
        let left = interp(fx, fy, v0, fx, fy + 1, v3)
        switch idx {
        case 1: addSeg(left, bottom)
        case 2: addSeg(bottom, right)
        case 3: addSeg(left, right)
        case 4: addSeg(right, top)
        case 5: addSeg(left, top); addSeg(right, bottom)
        case 6: addSeg(bottom, top)
        case 7: addSeg(left, top)
        case 8: addSeg(top, left)
        case 9: addSeg(top, bottom)
        case 10: addSeg(top, right); addSeg(bottom, left)
        case 11: addSeg(top, right)
        case 12: addSeg(right, left)
        case 13: addSeg(right, bottom)
        case 14: addSeg(bottom, left)
        default: break
        }
    }
}

var loops = [[Pt]]()
while let firstKey = adj.keys.first {
    var curKey = firstKey
    var loop = [Pt]()
    while let list = adj[curKey], !list.isEmpty {
        var mutableList = list
        let edge = mutableList.removeFirst()
        if mutableList.isEmpty { adj.removeValue(forKey: curKey) } else { adj[curKey] = mutableList }
        loop.append(edge.1)
        curKey = edge.0
        if curKey == firstKey { break }
    }
    if loop.count >= 8 { loops.append(loop) }
}

guard let mainLoop = loops.max(by: { $0.count < $1.count }) else {
    fputs("No contour loop found\n", stderr); exit(4)
}

// Resample closed loop at uniform arc-length intervals (step ~ 14 px) after 2 Laplacian smoothing passes
var pts = mainLoop
for _ in 0..<6 {
    let n = pts.count
    var next = [Pt]()
    next.reserveCapacity(n)
    for i in 0..<n {
        let a = pts[(i - 1 + n) % n], b = pts[i], c = pts[(i + 1) % n]
        next.append(Pt(x: 0.25 * a.x + 0.5 * b.x + 0.25 * c.x, y: 0.25 * a.y + 0.5 * b.y + 0.25 * c.y))
    }
    pts = next
}

// Compute cumulative arc length
var totalLen = 0.0
let m = pts.count
for i in 0..<m {
    let a = pts[i], b = pts[(i + 1) % m]
    totalLen += hypot(b.x - a.x, b.y - a.y)
}
let targetSteps = max(24, Int((totalLen / 16.0).rounded()))
let stepLen = totalLen / Double(targetSteps)

var resampled = [Pt]()
resampled.reserveCapacity(targetSteps)
var curIdx = 0
var segStart = pts[0]
var segEnd = pts[1]
var segLen = hypot(segEnd.x - segStart.x, segEnd.y - segStart.y)
var distAlongSeg = 0.0
resampled.append(pts[0])
for _ in 1..<targetSteps {
    var need = stepLen
    while need > (segLen - distAlongSeg) {
        need -= (segLen - distAlongSeg)
        curIdx = (curIdx + 1) % m
        segStart = pts[curIdx]
        segEnd = pts[(curIdx + 1) % m]
        segLen = max(1e-6, hypot(segEnd.x - segStart.x, segEnd.y - segStart.y))
        distAlongSeg = 0.0
    }
    distAlongSeg += need
    let t = distAlongSeg / segLen
    resampled.append(Pt(x: segStart.x + t * (segEnd.x - segStart.x), y: segStart.y + t * (segEnd.y - segStart.y)))
}

let n = resampled.count
var d = String(format: "M %.2f %.2f", resampled[0].x, resampled[0].y)
let tension = 1.0 / 6.0
for i in 0..<n {
    let p0 = resampled[(i - 1 + n) % n]
    let p1 = resampled[i]
    let p2 = resampled[(i + 1) % n]
    let p3 = resampled[(i + 2) % n]
    let c1x = p1.x + (p2.x - p0.x) * tension
    let c1y = p1.y + (p2.y - p0.y) * tension
    let c2x = p2.x - (p3.x - p1.x) * tension
    let c2y = p2.y - (p3.y - p1.y) * tension
    d += String(format: " C %.2f %.2f %.2f %.2f %.2f %.2f", c1x, c1y, c2x, c2y, p2.x, p2.y)
}
d += " Z"
print(d)
