import Vision
import CoreImage
import AppKit
let a=CommandLine.arguments
let ctx=CIContext()
for f in a[2...]{
 let u=URL(fileURLWithPath:f);let h=VNImageRequestHandler(url:u);let r=VNGenerateForegroundInstanceMaskRequest()
 do{try h.perform([r]);guard let o=r.results?.first else{print(f,"none");continue}
 let n=u.deletingPathExtension().lastPathComponent
 print(n,o.allInstances.count)
 for i in o.allInstances{ let m=try o.generateScaledMaskForImage(forInstances:IndexSet(integer:i),from:h);let c=CIImage(cvPixelBuffer:m)
  try ctx.writePNGRepresentation(of:c,to:URL(fileURLWithPath:a[1]+"/\(n)_\(i).png"),format:.L8,colorSpace:CGColorSpaceCreateDeviceGray())}
 }catch{print(f,error)}
}
