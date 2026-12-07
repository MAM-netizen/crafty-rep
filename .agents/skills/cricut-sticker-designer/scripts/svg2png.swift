import Cocoa
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
guard args.count >= 5,
      let widthPx = Int(args[3]),
      let heightPx = Int(args[4]) else {
    fputs("Usage: svg2png <input.svg> <output.png> <widthPx> <heightPx> [dpi]\n", stderr)
    exit(1)
}
let dpi = args.count >= 6 ? (Double(args[5]) ?? 300.0) : 300.0

let svgURL = URL(fileURLWithPath: args[1])
guard let image = NSImage(contentsOf: svgURL) else {
    fputs("Failed to load SVG: \(args[1])\n", stderr)
    exit(2)
}

let colorSpace = CGColorSpaceCreateDeviceRGB()
guard let ctx = CGContext(
    data: nil,
    width: widthPx,
    height: heightPx,
    bitsPerComponent: 8,
    bytesPerRow: 0,
    space: colorSpace,
    bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue
) else {
    fputs("Failed to create CGContext\n", stderr)
    exit(3)
}

ctx.interpolationQuality = .high
ctx.setAllowsAntialiasing(true)
ctx.setShouldAntialias(true)

let nsCtx = NSGraphicsContext(cgContext: ctx, flipped: false)
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = nsCtx
image.draw(in: NSRect(x: 0, y: 0, width: widthPx, height: heightPx),
           from: NSRect(origin: .zero, size: image.size),
           operation: .sourceOver,
           fraction: 1.0)
NSGraphicsContext.restoreGraphicsState()

guard let cgImage = ctx.makeImage() else {
    fputs("Failed to make CGImage\n", stderr)
    exit(4)
}

let outURL = URL(fileURLWithPath: args[2])
guard let dest = CGImageDestinationCreateWithURL(outURL as CFURL, UTType.png.identifier as CFString, 1, nil) else {
    fputs("Failed to create image destination\n", stderr)
    exit(5)
}
let props: [CFString: Any] = [
    kCGImagePropertyDPIWidth: dpi,
    kCGImagePropertyDPIHeight: dpi
]
CGImageDestinationAddImage(dest, cgImage, props as CFDictionary)
if !CGImageDestinationFinalize(dest) {
    fputs("Failed to write PNG\n", stderr)
    exit(6)
}
print("Wrote \(args[2]) (\(widthPx)x\(heightPx) @ \(Int(dpi)) DPI)")
