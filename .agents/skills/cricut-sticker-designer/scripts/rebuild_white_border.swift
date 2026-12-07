import Cocoa
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
let inPath = args[1], outPath = args[2]
guard let img = NSImage(contentsOfFile: inPath),
      let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { exit(2) }
let w = cg.width, h = cg.height
var buf = [UInt8](repeating: 0, count: w * h * 4)
let cs = CGColorSpaceCreateDeviceRGB()
buf.withUnsafeMutableBytes { ptr in
    let ctx = CGContext(data: ptr.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                        space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    ctx.draw(cg, in: CGRect(x: 0, y: 0, width: w, height: h))
}

// Artwork only: dark ink (mx < 130) OR colored pixel (mx - mn > 24)
var art = [Bool](repeating: false, count: w * h)
for i in 0..<(w * h) {
    let r = Int(buf[i*4]), g = Int(buf[i*4+1]), b = Int(buf[i*4+2])
    let mn = min(r, min(g, b)), mx = max(r, max(g, b))
    if mx < 130 || (mx - mn) > 24 {
        art[i] = true
    }
}

let inf = 1e9
var dt = [Double](repeating: inf, count: w * h)
for i in 0..<(w * h) { if art[i] { dt[i] = 0.0 } }
func edt1d(_ f: [Double], _ n: Int) -> [Double] {
    var d = [Double](repeating: 0, count: n)
    var v = [Int](repeating: 0, count: n)
    var z = [Double](repeating: 0, count: n + 1)
    var k = 0; v[0] = 0; z[0] = -inf; z[1] = inf
    for q in 1..<n {
        var s = ((f[q] + Double(q * q)) - (f[v[k]] + Double(v[k] * v[k]))) / Double(2 * q - 2 * v[k])
        while s <= z[k] { k -= 1; s = ((f[q] + Double(q * q)) - (f[v[k]] + Double(v[k] * v[k]))) / Double(2 * q - 2 * v[k]) }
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
var col = [Double](repeating: 0, count: h)
for x in 0..<w { for y in 0..<h { col[y] = dt[y*w+x] }; let r = edt1d(col, h); for y in 0..<h { dt[y*w+x] = r[y] } }
var row = [Double](repeating: 0, count: w)
for y in 0..<h { let base = y*w; for x in 0..<w { row[x] = dt[base+x] }; let r = edt1d(row, w); for x in 0..<w { dt[base+x] = r[x] } }

// Dilate by R = 52 px (clean bold white vinyl rim at 2x resolution)
let rad = 52.0
var dilated = [Bool](repeating: false, count: w * h)
for i in 0..<(w * h) { dilated[i] = dt[i] <= rad * rad }

var outside = [Bool](repeating: false, count: w * h)
var q = [Int]()
func push(_ x: Int, _ y: Int) {
    let i = y * w + x
    if !dilated[i] && !outside[i] { outside[i] = true; q.append(i) }
}
for x in 0..<w { push(x, 0); push(x, h - 1) }
for y in 0..<h { push(0, y); push(w - 1, y) }
var head = 0
while head < q.count {
    let i = q[head]; head += 1
    let x = i % w, y = i / w
    if x > 0 { push(x - 1, y) }
    if x + 1 < w { push(x + 1, y) }
    if y > 0 { push(x, y - 1) }
    if y + 1 < h { push(x, y + 1) }
}

var minX = w, maxX = 0, minY = h, maxY = 0
for y in 0..<h {
    for x in 0..<w {
        if !outside[y*w+x] {
            if x < minX { minX = x }; if x > maxX { maxX = x }
            if y < minY { minY = y }; if y > maxY { maxY = y }
        }
    }
}

let pad = 16
let x0 = max(0, minX - pad), y0 = max(0, minY - pad)
let x1 = min(w - 1, maxX + pad), y1 = min(h - 1, maxY + pad)
let cw = x1 - x0 + 1, ch = y1 - y0 + 1

var outBuf = [UInt8](repeating: 0, count: cw * ch * 4)
for y in 0..<ch {
    for x in 0..<cw {
        let sx = x0 + x, sy = y0 + y
        let si = sy * w + sx
        let di = (y * cw + x) * 4
        if outside[si] {
            outBuf[di] = 0; outBuf[di+1] = 0; outBuf[di+2] = 0; outBuf[di+3] = 0
        } else {
            let dist = sqrt(dt[si])
            // Crisp Cricut-safe alpha edge
            let a: UInt8 = dist > (rad - 1.0) ? 200 : 255
            if dist > 4.0 {
                // Pure white vinyl border
                outBuf[di] = a; outBuf[di+1] = a; outBuf[di+2] = a; outBuf[di+3] = a
            } else {
                let af = Double(a) / 255.0
                outBuf[di] = UInt8((Double(buf[si*4]) * af).rounded())
                outBuf[di+1] = UInt8((Double(buf[si*4+1]) * af).rounded())
                outBuf[di+2] = UInt8((Double(buf[si*4+2]) * af).rounded())
                outBuf[di+3] = a
            }
        }
    }
}

let outCtx = CGContext(data: &outBuf, width: cw, height: ch, bitsPerComponent: 8, bytesPerRow: cw * 4,
                       space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
let cgOut = outCtx.makeImage()!
let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: outPath) as CFURL, UTType.png.identifier as CFString, 1, nil)!
CGImageDestinationAddImage(dest, cgOut, [kCGImagePropertyDPIWidth: 300.0, kCGImagePropertyDPIHeight: 300.0] as CFDictionary)
CGImageDestinationFinalize(dest)
print("Clean s6: \(cw)x\(ch)")
