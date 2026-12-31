$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$t=Get-Content "$PSScriptRoot/../work/translation/en/title.en.json" -Raw | ConvertFrom-Json
$b=[System.Drawing.Bitmap]::new(480,256)
$g=[System.Drawing.Graphics]::FromImage($b)
$g.SmoothingMode='AntiAlias'
function Set-TitleInk($color){[System.Drawing.ColorTranslator]::FromHtml($color)}
function Draw-TitlePath($shape,$ink,$width=0){
 if ($width -gt 0){
  $pen=[System.Drawing.Pen]::new((Set-TitleInk $ink),$width)
  $pen.LineJoin='Round'
  $g.DrawPath($pen,$shape)
  $pen.Dispose()
 }else{
  $brush=[System.Drawing.SolidBrush]::new((Set-TitleInk $ink))
  $g.FillPath($brush,$shape)
  $brush.Dispose()
 }
}
function New-TitleShape($coords){
 $shape=[System.Drawing.Drawing2D.GraphicsPath]::new()
 $pts=for($i=0;$i -lt $coords.Length;$i+=2){[System.Drawing.PointF]::new($coords[$i],$coords[$i+1])}
 $shape.AddPolygon([System.Drawing.PointF[]]$pts)
 return $shape
}
function New-TitleText($s,$face,$style,$x,$y,$w,$h,$slant){
 $font=[System.Drawing.FontFamily]::new($face)
 $shape=[System.Drawing.Drawing2D.GraphicsPath]::new()
 $shape.AddString($s,$font,$style,100,[System.Drawing.Point]::Empty,[System.Drawing.StringFormat]::GenericTypographic)
 $r=$shape.GetBounds()
 $sx=$w/$r.Width
 $sy=$h/$r.Height
 $m=[System.Drawing.Drawing2D.Matrix]::new($sx,0,-$slant*$sy,$sy,$x-$sx*$r.X+$slant*$sy*($r.Y+$r.Height/2),$y-$sy*$r.Y)
 $shape.Transform($m)
 $m.Dispose()
 $font.Dispose()
 return $shape
}
$shield=New-TitleShape @(108,53,240,45,372,53,385,63,375,120,381,130,367,158,240,172,113,158,99,130,105,120,95,63)
Draw-TitlePath $shield '#160f19' 8
Draw-TitlePath $shield '#fff8bc' 5
Draw-TitlePath $shield '#ee9817' 3
Draw-TitlePath $shield '#180f19'
$top=New-TitleShape @(104,58,240,50,376,58,365,116,115,116)
Draw-TitlePath $top '#761521'
$bottom=New-TitleShape @(105,126,375,126,364,154,240,166,116,154)
Draw-TitlePath $bottom '#132855'
$bar=New-TitleShape @(100,120,380,120,374,123,106,123)
Draw-TitlePath $bar '#ffcb42'
function Draw-TitleLetters($shape,$y,$h,$c1,$c2,$shadow,$rim,$base){
 $g.TranslateTransform(0,3)
 Draw-TitlePath $shape $shadow $rim
 Draw-TitlePath $shape $shadow
 $g.ResetTransform()
 Draw-TitlePath $shape '#100e19' ($rim+2)
 Draw-TitlePath $shape $base $rim
 $grad=[System.Drawing.Drawing2D.LinearGradientBrush]::new([System.Drawing.Rectangle]::new(0,$y,480,$h),(Set-TitleInk $c1),(Set-TitleInk $c2),90.0)
 $g.FillPath($grad,$shape)
 $grad.Dispose()
}
$main=New-TitleText $t.main 'Impact' 0 104 58 272 54 0.12
Draw-TitleLetters $main 57 56 '#ff5141' '#dc0000' '#ffb407' 4 '#ffffff'
$sub=New-TitleText $t.subtitle 'Impact' 0 117 128 246 23 0.12
Draw-TitleLetters $sub 127 25 '#6aafff' '#1333bc' '#ba6208' 2 '#fff5af'
$star=New-TitleShape @(240,153,242,157,247,157,243,160,244,165,240,162,236,165,237,160,233,157,238,157)
Draw-TitlePath $star '#ffde5c'
$g.FillRectangle([System.Drawing.Brushes]::Black,0,236,480,16)
$legal=New-TitleText ($t.rights -join '    ') 'Arial Narrow' 1 5 238 470 12 0
Draw-TitlePath $legal '#ffffff'
$buf=[System.IO.MemoryStream]::new()
$b.Save($buf,[System.Drawing.Imaging.ImageFormat]::Png)
[Convert]::ToBase64String($buf.ToArray())
