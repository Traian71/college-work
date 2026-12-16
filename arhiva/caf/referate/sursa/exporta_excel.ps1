# Exporta din Excel (instalat pe PC) tabelele si graficele din CAF LN rezolvare.xlsx, cate un PDF pe zona, in excel_export/.
# Ruleaza din radacina repo-ului. Fisierele se deschid doar pentru citire: retusurile (text taiat in celule, legenda sub
# grafic, virgula zecimala) sunt numai la export. PDF-urile sunt folosite de master_pdf.py.
$repo = (Get-Location).Path
$out = Join-Path $repo "arhiva\caf\referate\sursa\excel_export"
New-Item -ItemType Directory -Force $out | Out-Null
$reg = @(
 @(1,"Tema2","A1:Z7","L1_2"), @(1,"Tema3","A1:Y5","L1_3"), @(1,"Tema4","A1:H5","L1_4"), @(1,"Tema5","A1:K9","L1_5"), @(1,"Tema5","A11:K33","L1_5g"),
 @(2,"Aplicatie","A3:H36","L2_a"), @(2,"Aplicatie","J6:N20","L2_q"), @(2,"Aplicatie","J24:V41","L2_g1"), @(2,"Aplicatie","J43:V60","L2_g2"),
 @(2,"Problema","A1:I11","L2_p1"), @(2,"Problema","A13:I28","L2_p2"), @(2,"Problema","A30:O45","L2_pg"),
 @(3,"Aplicatie","A3:F27","L3_a"), @(3,"Intrebari","A1:A13","L3_i"),
 @(4,"Ex1","A1:F2","L4_1"), @(4,"Ex2","A1:D6","L4_2"), @(4,"Ex3","A1:B7","L4_3"), @(4,"Ex5","A1:D10","L4_5"),
 @(5,"Ex1","A1:Q3","L5_1"), @(5,"Ex2","A1:D5","L5_2"), @(5,"Ex3","A1:G13","L5_3"), @(5,"Ex3","A15:E29","L5_3g1"), @(5,"Ex3","A31:E45","L5_3g2"),
 @(5,"Ex4","A1:C7","L5_4"), @(5,"Ex5","A1:E5","L5_5"))
$xl = New-Object -ComObject Excel.Application
$xl.Visible = $false; $xl.DisplayAlerts = $false
$oldUse = $xl.UseSystemSeparators; $oldD = $xl.DecimalSeparator; $oldT = $xl.ThousandsSeparator
try {
  $xl.DecimalSeparator = ","; $xl.ThousandsSeparator = "."; $xl.UseSystemSeparators = $false
  foreach ($r in $reg) {
    $wb = $xl.Workbooks.Open((Join-Path $repo "caf\Lucrarea $($r[0])\CAF L$($r[0]) rezolvare.xlsx"), 0, $true)
    $ws = $wb.Worksheets.Item($r[1]); [void]$ws.Activate()
    switch ($r[3]) {
      "L1_2" { $b = $ws.Range("A4:A7").Borders.Item(9); $b.LineStyle = 1; $b.Weight = -4138 }
      { $_ -in "L1_3","L1_4" } {
        $ws.Range("A4:A5").Merge(); $ws.Range("A4").VerticalAlignment = -4108; $ws.Range("A4").HorizontalAlignment = -4108
        $ws.Rows("3:3").RowHeight = 15; $b = $ws.Range("A4:A5").Borders.Item(9); $b.LineStyle = 1; $b.Weight = -4138 }
      "L1_5" { $ws.Rows("4:5").RowHeight = 17; $ws.Range("C4:K5").VerticalAlignment = -4108; $ws.Range("C4:K4").Font.Size = 10 }
      "L2_q" { $ws.Columns("L").ColumnWidth = 22 }
      "L2_p2" { $ws.Columns("I").ColumnWidth = 22 }
      "L2_pg" { $ws.ChartObjects(2).Left = $ws.ChartObjects(1).Left + $ws.ChartObjects(1).Width + 12 }
      "L3_a" { $ws.Range("C25:F26").Merge(); $ws.Range("C25").WrapText = $true; $ws.Range("C25").VerticalAlignment = -4160; $ws.Rows("25:26").RowHeight = 16 }
    }
    foreach ($co in $ws.ChartObjects()) {
      $ch = $co.Chart
      if ($ch.HasTitle) { $ch.ChartTitle.IncludeInLayout = $true }
      if ($ch.HasLegend) { $ch.Legend.Position = -4107; $ch.Legend.IncludeInLayout = $true }
      foreach ($k in 1,2) { try { $ax = $ch.Axes($k); if ($ax.HasTitle) { $ax.AxisTitle.IncludeInLayout = $true } } catch {} }
    }
    $p = $ws.PageSetup
    $p.PrintArea = $r[2]; $p.PrintGridlines = $false; $p.PrintHeadings = $false
    foreach ($h in "LeftHeader","CenterHeader","RightHeader","LeftFooter","CenterFooter","RightFooter") { $p.$h = "" }
    $p.LeftMargin = 18; $p.RightMargin = 18; $p.TopMargin = 18; $p.BottomMargin = 18; $p.HeaderMargin = 0; $p.FooterMargin = 0
    $p.PaperSize = 9; $p.Orientation = $(if ($ws.Range($r[2]).Width -gt 545) { 2 } else { 1 })
    $p.Zoom = $false; $p.FitToPagesWide = 1; $p.FitToPagesTall = 1
    $ws.ExportAsFixedFormat(0, (Join-Path $out "$($r[3]).pdf"))
    $wb.Close($false)
  }
} finally {
  $xl.DecimalSeparator = $oldD; $xl.ThousandsSeparator = $oldT; $xl.UseSystemSeparators = $oldUse
  $xl.Quit(); [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)
}
"exportate: $((Get-ChildItem $out -Filter *.pdf).Count)"
