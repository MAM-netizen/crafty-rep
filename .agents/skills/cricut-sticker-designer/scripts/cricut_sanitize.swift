import Cocoa
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

// Removes any disconnected stray alpha speckles (keeps only largest connected opaque component)
// and outputs a crisp 300 DPI transparent PNG safe for Cricut Design Space Print-Then-Cut.
let args = CommandLine.arguments
guard args.count >= 3 else { exit(1) }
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

// Find connected components of pixels with alpha >= 100
var comp = [Int](repeating: -1, count: w * h)
var compSizes = [Int]()
var q = [Int]()
q.reserveCapacity(w * h / 4)

for i in 0..<(w * h) {
    if comp[i] == -1 && buf[i * 4 + 3] >= 100 {
        let cid = compSizes.count
        var count = 0
        comp[i] = cid
        q.removeAll(keepingCapacity: true)
        q.append(i)
        var head = 0
        while head < q.count {
            let cur = q[head]; head += 1; count += 1
            let x = cur % w, y = cur / w
            if x > 0 { let n = cur - 1; if comp[n] == -1 && buf[n*4+3] >= 100 { comp[n] = cid; q.append(n) } }
            if x + 1 < w { let n = cur + 1; if comp[n] == -1 && buf[n*4+3] >= 100 { comp[n] = cid; q.append(n) } }
            if y > 0 { let n = cur - w; if comp[n] == -1 && buf[n*4+3] >= 100 { comp[n] = cid; q.append(n) } }
            if y + 1 < h { let n = cur + w; if comp[n] == -1 && buf[n*4+3] >= 100 { comp[n] = cid; q.append(n) } }
        }
        compSizes.append(count)
    }
}

guard let mainCid = compSizes.enumerated().max(by: { $0.element < $1.element })?.offset else { exit(3) }
var removed = 0
for i in 0..<(w * h) {
    if comp[i] != mainCid {
        if buf[i * 4 + 3] > 0 { removed += 1 }
        buf[i * 4] = 0; buf[i * 4 + 1] = 0; buf[i * 4 + 2] = 0; buf[i * 4 + 3] = 0
    } else if buf[i * 4 + 3] < 240 {
        // Keep clean white anti-aliased edge
        let a = buf[i * 4 + 3]
        buf[i * 4] = a; buf[i * 4 + 1] = a; buf[i * 4 + 2] = a; buf[i * 4 + 3] = a
    }
}

let outCtx = CGContext(data: &buf, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                       space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
let cgOut = outCtx.makeImage()!
let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: outPath) as CFURL, UTType.png.identifier as CFString, 1, nil)!
CGImageDestinationAddImage(dest, cgOut, [kCGImagePropertyDPIWidth: 300.0, kCGImagePropertyDPIHeight: 300.0] as CFDictionary)
CGImageDestinationFinalize(dest)
print("Sanitized \(outPath): \(w)x\(h), components=\(compSizes.count), strayPixelsRemoved=\(removed)")
