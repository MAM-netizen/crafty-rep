import Cocoa
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

// Mode:
//   extract <in.jpg> <out.png> <mode: beige|white_shadow>
//   probe <in.jpg>

let args = CommandLine.arguments
guard args.count >= 3 else { exit(1) }

func loadPixels(_ path: String) -> (Int, Int, [UInt8]) {
    guard let img = NSImage(contentsOf: URL(fileURLWithPath: path)),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        fatalError("Cannot load \(path)")
    }
    let w = cg.width, h = cg.height
    var buf = [UInt8](repeating: 0, count: w * h * 4)
    let cs = CGColorSpaceCreateDeviceRGB()
    buf.withUnsafeMutableBytes { ptr in
        let ctx = CGContext(data: ptr.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                            space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
        ctx.draw(cg, in: CGRect(x: 0, y: 0, width: w, height: h))
    }
    return (w, h, buf)
}

if args[1] == "probe" {
    let (w, h, buf) = loadPixels(args[2])
    print("\(args[2]): \(w)x\(h)")
    // Scan horizontal middle line y = h/2 from left until dark ink
    let y = h / 2
    var samples = [String]()
    for x in stride(from: 0, to: w / 2, by: 4) {
        let i = (y * w + x) * 4
        let r = buf[i], g = buf[i+1], b = buf[i+2]
        if min(r, g, b) < 252 {
            samples.append("x=\(x):(\(r),\(g),\(b))")
            if samples.count >= 25 { break }
        }
    }
    print("  midline non-252 samples:", samples.joined(separator: " "))
    exit(0)
}

guard args.count >= 5 else { exit(1) }
let inPath = args[2]
let outPath = args[3]
let mode = args[4]

var (w, h, buf) = loadPixels(inPath)

@inline(__always)
func rgb(_ idx: Int) -> (Int, Int, Int) {
    let o = idx * 4
    return (Int(buf[o]), Int(buf[o+1]), Int(buf[o+2]))
}

var bg = [Bool](repeating: false, count: w * h)

if mode == "beige" {
    // Flood-fill from outer border through non-pure-white & non-dark-ink pixels
    var q = [Int]()
    q.reserveCapacity(w * h / 2)
    func canBeBg(_ idx: Int) -> Bool {
        let (r, g, b) = rgb(idx)
        let mn = min(r, min(g, b))
        let mx = max(r, max(g, b))
        // Pure white sticker vinyl border has mn >= 238 and low diff
        if mn >= 238 && (mx - mn) <= 14 { return false }
        // Dark ink outlines inside artwork
        if mx < 165 { return false }
        return true
    }
    func push(_ x: Int, _ y: Int) {
        let idx = y * w + x
        if !bg[idx] && canBeBg(idx) { bg[idx] = true; q.append(idx) }
    }
    for x in 0..<w { push(x, 0); push(x, h - 1) }
    for y in 0..<h { push(0, y); push(w - 1, y) }
    var head = 0
    while head < q.count {
        let idx = q[head]; head += 1
        let x = idx % w, y = idx / w
        if x > 0 { push(x - 1, y) }
        if x + 1 < w { push(x + 1, y) }
        if y > 0 { push(x, y - 1) }
        if y + 1 < h { push(x, y + 1) }
    }
} else {
    // white_shadow: 2-phase flood-fill + distance-bounded shadow stripping
    // Phase 1: Outer pure-white background (mn >= 246)
    var q = [Int]()
    q.reserveCapacity(w * h / 2)
    func isWhite(_ idx: Int) -> Bool {
        let (r, g, b) = rgb(idx)
        return min(r, min(g, b)) >= 247
    }
    func push1(_ x: Int, _ y: Int) {
        let idx = y * w + x
        if !bg[idx] && isWhite(idx) { bg[idx] = true; q.append(idx) }
    }
    for x in 0..<w { push1(x, 0); push1(x, h - 1) }
    for y in 0..<h { push1(0, y); push1(w - 1, y) }
    var head = 0
    while head < q.count {
        let idx = q[head]; head += 1
        let x = idx % w, y = idx / w
        if x > 0 { push1(x - 1, y) }
        if x + 1 < w { push1(x + 1, y) }
        if y > 0 { push1(x, y - 1) }
        if y + 1 < h { push1(x, y + 1) }
    }
    // Phase 2: Strip the soft gray drop shadow immediately outside the white vinyl border
    // (Pixels adjacent to Phase 1 bg that are gray shadow: mn >= 180 and mn < 247 and low chroma)
    var q2 = [Int]()
    func isShadow(_ idx: Int) -> Bool {
        let (r, g, b) = rgb(idx)
        let mn = min(r, min(g, b))
        let mx = max(r, max(g, b))
        return mn >= 180 && mn < 247 && (mx - mn) <= 18
    }
    for y in 1..<(h - 1) {
        for x in 1..<(w - 1) {
            let idx = y * w + x
            if !bg[idx] && isShadow(idx) {
                if bg[idx - 1] || bg[idx + 1] || bg[idx - w] || bg[idx + w] {
                    bg[idx] = true; q2.append(idx)
                }
            }
        }
    }
    var h2 = 0
    while h2 < q2.count {
        let idx = q2[h2]; h2 += 1
        let x = idx % w, y = idx / w
        let nbrs = [x > 0 ? idx - 1 : -1, x + 1 < w ? idx + 1 : -1, y > 0 ? idx - w : -1, y + 1 < h ? idx + w : -1]
        for ni in nbrs where ni >= 0 {
            if !bg[ni] && isShadow(ni) { bg[ni] = true; q2.append(ni) }
        }
    }
}

// Compute tight bounding box of foreground & gentle 1px fringe cleanup
var minX = w, maxX = 0, minY = h, maxY = 0
for y in 0..<h {
    for x in 0..<w {
        let idx = y * w + x
        if !bg[idx] {
            if x < minX { minX = x }
            if x > maxX { maxX = x }
            if y < minY { minY = y }
            if y > maxY { maxY = y }
        }
    }
}

// Apply alpha mask (with 1px soft edge on immediate neighbors of bg)
var alpha = [UInt8](repeating: 255, count: w * h)
for y in 0..<h {
    for x in 0..<w {
        let idx = y * w + x
        if bg[idx] {
            alpha[idx] = 0
        } else {
            var bgCount = 0
            for dy in -1...1 {
                for dx in -1...1 {
                    let nx = x + dx, ny = y + dy
                    if nx >= 0 && nx < w && ny >= 0 && ny < h && bg[ny * w + nx] { bgCount += 1 }
                }
            }
            if bgCount >= 4 { alpha[idx] = 160 }
            else if bgCount >= 2 { alpha[idx] = 225 }
        }
    }
}

// Crop tightly with 12px padding
let pad = 12
let x0 = max(0, minX - pad), y0 = max(0, minY - pad)
let x1 = min(w - 1, maxX + pad), y1 = min(h - 1, maxY + pad)
let cw = x1 - x0 + 1, ch = y1 - y0 + 1

var outBuf = [UInt8](repeating: 0, count: cw * ch * 4)
for y in 0..<ch {
    for x in 0..<cw {
        let si = (y0 + y) * w + (x0 + x)
        let di = (y * cw + x) * 4
        let a = alpha[si]
        if a == 0 {
            outBuf[di] = 0; outBuf[di+1] = 0; outBuf[di+2] = 0; outBuf[di+3] = 0
        } else {
            // Un-premultiply if needed or keep bright white border pure white
            let r = Int(buf[si * 4]), g = Int(buf[si * 4 + 1]), b = Int(buf[si * 4 + 2])
            let af = Double(a) / 255.0
            outBuf[di] = UInt8((Double(r) * af).rounded())
            outBuf[di+1] = UInt8((Double(g) * af).rounded())
            outBuf[di+2] = UInt8((Double(b) * af).rounded())
            outBuf[di+3] = a
        }
    }
}

let cs = CGColorSpaceCreateDeviceRGB()
let ctx = CGContext(data: &outBuf, width: cw, height: ch, bitsPerComponent: 8, bytesPerRow: cw * 4,
                    space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
let cgOut = ctx.makeImage()!
let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: outPath) as CFURL, UTType.png.identifier as CFString, 1, nil)!
CGImageDestinationAddImage(dest, cgOut, [kCGImagePropertyDPIWidth: 300.0, kCGImagePropertyDPIHeight: 300.0] as CFDictionary)
CGImageDestinationFinalize(dest)
print("Extracted \(outPath): \(cw)x\(ch)")
