$ErrorActionPreference='Stop'
$path="$PSScriptRoot/../work/source"
$logo=[Convert]::FromBase64String((& "$PSScriptRoot/type_title.ps1"))
$stream=[System.IO.MemoryStream]::new($logo)
$stamp=[System.Drawing.Bitmap]::FromStream($stream)
. "$PSScriptRoot/type_title.ps1" | Out-Null
function New-TextPage($name){

 $inputImage=[System.Drawing.Bitmap]::FromFile("$path/$name.png")
 $page=[System.Drawing.Bitmap]::new($inputImage.Width,$inputImage.Height,[System.Drawing.Imaging.PixelFormat]::Format24bppRgb)
 $canvas=[System.Drawing.Graphics]::FromImage($page)
 $canvas.SmoothingMode='AntiAlias'
 $canvas.InterpolationMode='HighQualityBicubic'
 $canvas.DrawImageUnscaled($inputImage,0,0)
 $inputImage.Dispose()
 return $page,$canvas
}
$b,$g=New-TextPage 'checkicon0'
$g.DrawImage($stamp,[System.Drawing.Rectangle]::new(18,7,108,56),85,35,310,144,[System.Drawing.GraphicsUnit]::Pixel)
$b.Save("$path/englishIcon.png",[System.Drawing.Imaging.ImageFormat]::Png)
$b,$g=New-TextPage 'checkms_bg03'
$panel=New-TitleShape @(196,0,479,0,479,272,196,272,196,255,184,255,184,198,196,198)
Draw-TitlePath $panel '#ffce18' 5
Draw-TitlePath $panel '#171219'
$lines=Get-Content "$PSScriptRoot/../work/translation/en/save_art.en.json" -Raw | ConvertFrom-Json
for($i=0;$i -lt 8;$i++){
 $line=New-TitleText $lines[$i] 'Impact' 0 209 (10+32*$i) 257 22 0.06
 Draw-TitlePath $line '#750919' 3
 Draw-TitlePath $line '#ffb568' 1
 Draw-TitlePath $line '#cb202c'
}
$badge=New-TitleShape @(5,184,188,184,188,270,5,270)
Draw-TitlePath $badge '#ffce18' 3
Draw-TitlePath $badge '#171219'
$g.DrawImage($stamp,[System.Drawing.Rectangle]::new(7,186,180,82),85,35,310,144,[System.Drawing.GraphicsUnit]::Pixel)
$b.Save("$path/englishBG.png",[System.Drawing.Imaging.ImageFormat]::Png)
