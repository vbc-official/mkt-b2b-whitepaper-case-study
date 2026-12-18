<#
.SYNOPSIS
PowerShell runner for standalone skill repository mkt-b2b-whitepaper-case-study.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mkt-b2b-whitepaper-case-study'
)

$ErrorActionPreference = 'Stop'
$SkillId = '163'
$SkillSlug = 'mkt-b2b-whitepaper-case-study'
$RepoUrl = 'https://github.com/vbc-official/mkt-b2b-whitepaper-case-study.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin dự án / Chủ đề chuyên sâu'; Detail = 'Với Case Study: tên khách hàng (hoặc mô tả ẩn danh), bài toán ban đầu, giải pháp triển khai, kết quả đo lường. Với Whitepaper: chủ đề/xu hướng ngành và góc nhìn độc quyền.' },
    @{ Field = 'Số liệu chứng minh (Hard Metrics)'; Detail = 'Tỷ lệ tiết kiệm chi phí, thời gian hoàn vốn, năng suất tăng thêm hoặc dữ liệu khảo sát thực tế.' },
    @{ Field = 'Trích dẫn nhân vật (Quotes)'; Detail = 'Phát biểu của đại diện khách hàng (Case Study) hoặc chuyên gia nội bộ (Whitepaper).' },
    @{ Field = 'Tình trạng bảo mật (NDA)'; Detail = 'Khách hàng có cho phép công khai tên/logo và số liệu tuyệt đối hay chỉ dùng tỷ lệ % và mô tả ngành.' }
)
$Checklist = @(
    'Dàn ý chi tiết và Bản thảo hoàn chỉnh cho Case Study hoặc Whitepaper.',
    'Khối Executive Summary (3 chỉ số nổi bật) và Bảng so sánh Trước - Sau.',
    'Gợi ý biểu đồ/visual minh họa và CTA cuối tài liệu.',
    'Checklist kiểm tra quyền công bố thông tin (NDA) và nguồn trích dẫn số liệu.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Biên soạn Whitepaper và Case Study thuyết phục khách hàng B2B'
            Category = 'SEO, Nội dung, Social & Thương hiệu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
