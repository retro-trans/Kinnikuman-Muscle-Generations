$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$out=foreach($row in Get-Content "$PSScriptRoot/../work/translation/en/results.txt"){
 $label,$w,$h=$row.Split('|')
 $w=[int]$w
 $h=[int]$h
 $bmp=[System.Drawing.Bitmap]::new($w,$h)
 $g=[System.Drawing.Graphics]::FromImage($bmp)
 $g.SmoothingMode='AntiAlias'
 $family=if($h -ge 20){'Arial Black'}else{'Arial'}
 $font=[System.Drawing.FontFamily]::new($family)
 $path=[System.Drawing.Drawing2D.GraphicsPath]::new()
 $bold=if($h -ge 20){0}else{1}
 $path.AddString($label,$font,$bold,48,[System.Drawing.Point]::Empty,[System.Drawing.StringFormat]::GenericTypographic)
 $box=$path.GetBounds()
 $pad=if($h -ge 32){4}elseif($h -eq 24){3}else{0.5}
 $sy=($h-2*$pad)/$box.Height
 $sx=[Math]::Min($sy*1.2,($w-2*$pad)/$box.Width)
 $matrix=[System.Drawing.Drawing2D.Matrix]::new($sx,0,0,$sy,$w/2-($box.X+$box.Width/2)*$sx,$h/2-($box.Y+$box.Height/2)*$sy)
 $path.Transform($matrix)
 $g.FillPath([System.Drawing.Brushes]::White,$path)
 $buf=[System.IO.MemoryStream]::new()
 $bmp.Save($buf,[System.Drawing.Imaging.ImageFormat]::Png)
 @{label=$label;glyphs=[Convert]::ToBase64String($buf.ToArray())}
 foreach($obj in @($matrix,$buf,$path,$font,$g,$bmp)){$obj.Dispose()}
}
ConvertTo-Json -InputObject $out -Compress
