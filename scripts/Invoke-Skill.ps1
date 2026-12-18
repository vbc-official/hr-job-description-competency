<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-job-description-competency.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-job-description-competency'
)

$ErrorActionPreference = 'Stop'
$SkillId = '068'
$SkillSlug = 'hr-job-description-competency'
$RepoUrl = 'https://github.com/vbc-official/hr-job-description-competency.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin định danh vị trí'; Detail = 'Chức danh, cấp bậc, phòng ban, báo cáo trực tiếp cho ai, quản lý bao nhiêu nhân sự.' },
    @{ Field = 'Mục tiêu cốt lõi của vị trí (Job Purpose)'; Detail = 'Vị trí này tồn tại để giải quyết bài toán gì cho tổ chức.' },
    @{ Field = 'Danh sách nhiệm vụ chính'; Detail = 'Các đầu việc hàng ngày, hàng tuần, định kỳ và tỷ trọng thời gian ước tính.' },
    @{ Field = 'Yêu cầu đầu vào và năng lực'; Detail = 'Trình độ học vấn, kinh nghiệm tối thiểu, kỹ năng chuyên môn và năng lực hành vi.' }
)
$Checklist = @(
    'Bản mô tả công việc (JD) hoàn chỉnh gồm: Định danh, Mục tiêu, KRA, Quyền hạn, Yêu cầu đầu vào.',
    'Bảng Khung năng lực vị trí (ASK) kèm thang đo cấp độ thành thạo 1-5.',
    'Danh sách 3-5 KPI mẫu tương ứng với vị trí.',
    'Phiên bản tóm tắt dùng để đăng tin tuyển dụng (Job Posting) thu hút ứng viên.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế Bản mô tả công việc (JD) và Khung năng lực vị trí'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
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
