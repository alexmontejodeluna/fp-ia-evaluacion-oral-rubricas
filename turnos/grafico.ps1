# Alejandro Montejo de Luna · Gráfico reproducible en Windows con System.Drawing
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$data = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'ejemplo.json') -Raw -Encoding utf8 | ConvertFrom-Json

$font = 'Segoe UI'
$ink = '#102F3D'
$quiet = '#395765'
$teal = '#007463'
$orange = '#C94B1C'
$bmp = [System.Drawing.Bitmap]::new(1560,1170)
$surface = [System.Drawing.Graphics]::FromImage($bmp)
$surface.SmoothingMode = 'AntiAlias'
$surface.TextRenderingHint = 'AntiAliasGridFit'
function New-PlotBrush($hex) {return [System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($hex))}
function Write-PlotText($s,$x,$y,$size,$color,$weight='Regular') {
    $brush=New-PlotBrush $color
    $face=[System.Drawing.Font]::new($font,[float]$size,[System.Drawing.FontStyle]$weight,[System.Drawing.GraphicsUnit]::Pixel)
    $surface.DrawString([string]$s,$face,$brush,[float]$x,[float]$y)
    $face.Dispose()
    $brush.Dispose()
}
function Paint-Block($x,$y,$w,$h,$hex) {
    $brush=New-PlotBrush $hex
    $surface.FillRectangle($brush,[float]$x,[float]$y,[float]$w,[float]$h)
    $brush.Dispose()
}
$paper='#F6F4EA'
$white='#FFFFFF'
$light='#DDE4E7'
$rust='#A74322'
$def=$data.defense+$data.turnover
$rev=$data.review+$data.turnover
$cap=$data.session-$data.setup
if ($cap -ne 44 -or $data.total -ne 174) {throw 'Comprueba el ejemplo publicado'}
Paint-Block 0 0 1560 1170 $paper
Paint-Block 70 53 33 33 $teal
Write-PlotText 'COORDINACIÓN DOCENTE    /    EVALUACIÓN DE IA' 120 46 31 $teal Bold
Write-PlotText "¿Caben $($data.total) minutos en $($cap*4)?" 60 105 85 $ink Bold
Write-PlotText "$($data.group) defensas y $($data.extensions) ampliaciones. Cada clase deja $cap minutos útiles de $($data.session)." 69 230 39 $quiet
function Paint-ChartKey($left,$color,$label) {
    Paint-Block $left 337 33 33 $color
    Write-PlotText $label ($left+50) 326 32 $ink Bold
}
Paint-ChartKey 75 $teal "Defensa · $def min"
Paint-ChartKey 534 $rust "Ampliación · $rev min"
Paint-ChartKey 1096 $light 'Tiempo libre'
function Paint-ClassPanel($left,$rows,$header) {
    Paint-Block $left 411 694 501 $white
    Write-PlotText $header ($left+28) 435 34 $ink Bold
    Write-PlotText "$($rows.Count) clases" ($left+26) 480 52 $ink Bold
    $unit=12
    $i=0
    foreach($row in $rows) {
        $top=580+$i*63
        $ini=$left+130
        Write-PlotText ("C"+($i+1)) ($left+33) ($top-5) 31 $quiet Bold
        Paint-Block $ini $top ($cap*$unit) 36 $light
        for ($j=0; $j -lt $row[0];$j++){
            Paint-Block $ini $top ($def*$unit-3) 36 $teal
            $ini+=$def*$unit
        }
        for ($j=0; $j -lt $row[1];$j++){
            Paint-Block $ini $top ($rev*$unit-3) 36 $rust
            $ini+=$rev*$unit
        }
        $i++
    }
}
Paint-ClassPanel 70 $data.strict 'Todas las defensas primero'
Paint-ClassPanel 796 $data.flex 'Dos ampliaciones ya confirmadas'
Write-PlotText 'Los huecos de 3 y 8 minutos no se pueden juntar.' 68 937 45 $ink Bold
Write-PlotText 'Si hay dos casos confirmados tras la segunda clase, sus ampliaciones caben en la tercera.' 70 1006 31 $quiet
Write-PlotText 'Alejandro Montejo de Luna' 70 1092 31 $teal Bold
Write-PlotText 'Ejemplo sintético · Cada turno incluye 1 min de registro' 715 1092 29 $quiet
$bmp.Save((Join-Path $PSScriptRoot 'agenda.png'),[System.Drawing.Imaging.ImageFormat]::Png)
$surface.Dispose()
$bmp.Dispose()
