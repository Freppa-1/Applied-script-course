# Ovning 3 - Windows Defender telemetri
# Hamtar de senaste detektionerna (Event ID 1116) och atgarderna (Event ID 1117)
# fran Windows Defenders loggkanal och skriver ut dem i terminalen.

Write-Host "=== Windows Defender Telemetri (Event ID 1116 & 1117) ===" -ForegroundColor Cyan

# Snabb oversikt direkt fran Defender-modulen (2 senaste detektioner)
Write-Host "`n--- Get-MpThreatDetection (2 senaste) ---" -ForegroundColor Cyan
Get-MpThreatDetection |
    Select-Object -First 2 InitialDetectionTime, ThreatID, Resources, ActionSuccess |
    Format-List

# Hamta de 4 senaste handelserna fran Defender-loggen (Event ID 1116 & 1117)
$events = Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Windows Defender/Operational'
    Id      = 1116, 1117
} -MaxEvents 4 -ErrorAction SilentlyContinue

if ($events) {
    $events | Format-List TimeCreated, Id, Message
} else {
    Write-Host "Inga logghandelser hittades. Kor 'python Windows-EDR.py' forst!" -ForegroundColor Red
}
