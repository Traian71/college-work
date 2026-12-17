# Transformă un docx în PDF cu Word. Folosire: powershell -File docx_in_pdf.ps1 <intrare.docx> <iesire.pdf>
param([string]$Intrare, [string]$Iesire)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open((Resolve-Path $Intrare).Path, $false, $true)
    $doc.ExportAsFixedFormat([System.IO.Path]::GetFullPath($Iesire), 17)
    $doc.Close($false)
} finally { $word.Quit() }
