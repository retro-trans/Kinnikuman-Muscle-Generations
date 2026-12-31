$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$rows=Get-Content "$PSScriptRoot/../work/translation/en/banners.txt"
$out=foreach($row in $rows){
 $label,$width=$row.Split('|')
 $bmp=[System.Drawing.Bitmap]::new(256,32)
 $g=[System.Drawing.Graphics]::FromImage($bmp)
 $g.SmoothingMode='AntiAlias'
 $font=[System.Drawing.FontFamily]::new('Arial Black')
 $path=[System.Drawing.Drawing2D.GraphicsPath]::new()
 $path.AddString($label,$font,0,28,[System.Drawing.Point]::Empty,[System.Drawing.StringFormat]::GenericTypographic)
 $box=$path.GetBounds()
 $sx=[Math]::Min(1.05,([int]$width-6)/$box.Width)
 $sy=[Math]::Min(1.12,24/$box.Height)
 $matrix=[System.Drawing.Drawing2D.Matrix]::new($sx,0,0,$sy,3-$box.X*$sx,16-($box.Y+$box.Height/2)*$sy)
 $path.Transform($matrix)
 $pen=[System.Drawing.Pen]::new([System.Drawing.Color]::White,4)
 $pen.LineJoin='Round'
 $g.DrawPath($pen,$path)
 $g.FillPath([System.Drawing.Brushes]::Red,$path)
 $buf=[System.IO.MemoryStream]::new()
 $bmp.Save($buf,[System.Drawing.Imaging.ImageFormat]::Png)
 @{label=$label;scale=$sx;glyphs=[Convert]::ToBase64String($buf.ToArray())}
 foreach($obj in @($matrix,$pen,$buf,$path,$font,$g,$bmp)){$obj.Dispose()}
}
ConvertTo-Json -InputObject $out -Compress
