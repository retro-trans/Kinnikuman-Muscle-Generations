# Emit proportional text-only glyph planes to stdout as a JSON array.
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$rows = Get-Content -LiteralPath "$PSScriptRoot/../work/translation/en/quotes.txt"
$out = foreach($line in $rows){
 $fields=$line.Split('|')
 $bmp=[System.Drawing.Bitmap]::new(480,128)
 $g=[System.Drawing.Graphics]::FromImage($bmp)
 $g.Clear([System.Drawing.Color]::Black)
 $g.TextRenderingHint='AntiAliasGridFit'
 $fmt=[System.Drawing.StringFormat]::GenericTypographic
 $fmt.Alignment='Center'
 $fmt.LineAlignment='Center'
 $font=[System.Drawing.Font]::new('Arial',15,[System.Drawing.FontStyle]::Bold,[System.Drawing.GraphicsUnit]::Pixel)
 $name=[System.Drawing.Font]::new('Arial',12,[System.Drawing.FontStyle]::Bold,[System.Drawing.GraphicsUnit]::Pixel)
 $width=0
 for($i=1;$i -lt $fields.Count;$i++){
  $s=$fields[$i]
  $width=[Math]::Max($width,$g.MeasureString($s,$font,1000,$fmt).Width)
  $g.DrawString($s,$font,[System.Drawing.Brushes]::White,240,($i*16-7),$fmt)
 }
 $g.DrawString($fields[0].ToUpperInvariant(),$name,[System.Drawing.Brushes]::White,240,110,$fmt)
 $buf=[System.IO.MemoryStream]::new()
 $bmp.Save($buf,[System.Drawing.Imaging.ImageFormat]::Png)
 @{width=$width;glyphs=[Convert]::ToBase64String($buf.ToArray())}
 $buf.Dispose()
 $name.Dispose()
 $font.Dispose()
 $g.Dispose()
 $bmp.Dispose()
}
ConvertTo-Json -InputObject $out -Compress
