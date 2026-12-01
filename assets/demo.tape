# assets/demo.tape — 20-second Before vs. After Proof
Output assets/demo.gif
Output assets/demo.mp4

Set Shell "bash"
Set FontSize 16
Set Width 1200
Set Height 680
Set Padding 24
Set Theme "Catppuccin Mocha"
Set TypingSpeed 45ms
Set Framerate 30

# Beat 1: Show scanner catching dead-end routes and missing telemetry (Before)
Type "# 1. Scan uninstrumented onboarding flow with dead ends"
Enter
Sleep 600ms
Type "python3 scripts/check_funnel_events.py --project-dir tests/fixtures/non_compliant_project --strict"
Enter
Sleep 3500ms

# Beat 2: Scan compliant activation flow with verified telemetry and active empty states (After)
Type "# 2. Scan compliant activation flow with full telemetry"
Enter
Sleep 600ms
Type "python3 scripts/check_funnel_events.py --project-dir tests/fixtures/compliant_project --strict"
Enter
Sleep 4000ms
