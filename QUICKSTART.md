# Daily SOP - Quick Start Guide (5 minutes)

## Installation (2 minutes)

```bash
cd /path/to/daily_sop
pip install -r requirements.txt
chmod +x daily_sop.py
```

## Your First Day (3 minutes)

### Morning (30 seconds)
```bash
./daily_sop.py plan
```

**You'll see:**
- Today's theme (e.g., "周一: 产品开发日 - ClipMarts Sprint")
- Time blocks (e.g., "2h - ClipMarts development")
- Your consistency streak
- Reminder: "Complete at least 1 Linear issue today"

**Action:** Pick the first task, work on it.

### After Each Task (10 seconds)
```bash
./daily_sop.py done 0        # or
./daily_sop.py done --task "ClipMarts"
```

**You'll see:**
- ✅ Marked as done: [Task name]
- Progress: X/Y tasks done

**Action:** Move to next task.

### Friday Evening (1 hour)
```bash
./daily_sop.py review
```

**You'll see:**
- Last 7 days of work
- How many days you were active
- Consistency percentage

**Action:** Open `weekly_review_template.md` and fill it out (15-45 min depending on detail level).

### Anytime You Need Motivation
```bash
./daily_sop.py streak
```

**You'll see:**
- 🔥 Streak: X days
- Last active day

---

## What You're Tracking

### Daily
✅ At least 1 Linear issue
✅ Today's theme focus

### Weekly
📊 Days active (out of 7)
📊 Tasks completed
📊 Consistency percentage

### Monthly
📈 Streak trends
💪 Energy patterns
🚀 Product progress

---

## The Daily Ritual (Total: 3-5 minutes)

```
Morning (30s):
  ./daily_sop.py plan
  → Pick first task

Throughout Day (10s per task):
  [Do work]
  ./daily_sop.py done 0
  [Next task]

Friday (1 hour):
  ./daily_sop.py review
  [Fill weekly_review_template.md]

Anytime (10s):
  ./daily_sop.py streak  [For motivation]
```

---

## The Weekly Themes (Memorize These)

| Day | Focus | Hours |
|-----|-------|-------|
| Mon | ClipMarts development | 2h |
| Tue | Content script + community | 2h |
| Wed | Solo Unicorn Platform | 2h |
| Thu | Video record + publish | 2h |
| Fri | Community + review | 2h |
| Sat | Overflow/flex | 2-4h |
| Sun | Light work + ideas | 1-2h |

That's it. You don't need to think about what to work on - the day already tells you.

---

## Common Commands

```bash
# See today's plan
./daily_sop.py plan

# Mark tasks complete
./daily_sop.py done 0                    # By position
./daily_sop.py done --task "ClipMarts"   # By name

# See this week's summary
./daily_sop.py review

# Check your streak
./daily_sop.py streak

# Reset everything (⚠️ DANGEROUS)
./daily_sop.py init --clear
```

---

## Your Most Important Rules

1. **One task at a time** - No multitasking
2. **One Linear issue per day minimum** - This is non-negotiable
3. **Friday review is mandatory** - 1 hour, no exceptions
4. **No new projects** - Until ClipMarts has first paying user
5. **Low energy days still count** - Do community work (30 min) instead of nothing

---

## Expected Output Examples

### `./daily_sop.py plan` Output

```
📅 MONDAY - 产品开发日 - ClipMarts Sprint

Today's Focus Blocks
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━┳━━━━━━━━━━┓
┃ Task                          ┃ Time ┃ Status   ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━╇━━━━━━━━━━┩
│ ClipMarts development - GTM   │ 2h   │ ⏳ To Do │
└───────────────────────────────┴──────┴──────────┘

Total Time: 2h | Completed: 0/1

🔥 Consistency Streak: 3 days

📋 Remember:
  • Complete at least 1 Linear issue today
  • One thing at a time
  • Use 'done' command to mark tasks as complete
```

### `./daily_sop.py done 0` Output

```
✅ Marked as done: ClipMarts development - GTM
Progress: 1/1 tasks done
```

### `./daily_sop.py review` Output

```
Weekly Summary (Last 7 Days)

┏━━━━━━━━━━━━━━━━┳━━━━━┳════════════┓
┃ Date           ┃     ┃ Status     ┃
┡━━━━━━━━━━━━━━━━╇━━━━━╇════════════┩
│ Mon 03-17      │     │ ✅ 1/1    │
│ Tue 03-18      │     │ ✅ 2/2    │
│ Wed 03-19      │     │ ✅ 1/1    │
│ Thu 03-20      │     │ ⊘ Rest    │
│ Fri 03-21      │     │ ✅ 2/2    │
│ Sat 03-22      │     │ ✅ 3/3    │
│ Sun 03-23      │     │ ✅ 1/1    │
└────────────────┴─────┴────────────┘

This Week Summary:
  • Active Days: 6/7
  • Tasks Completed: 11
  • Consistency: 86%

Next Review Date: Friday
Use 'weekly_review_template.md' to document your progress
```

### `./daily_sop.py streak` Output

```
🔥🔥🔥

Consistency Streak: 6 days

Last active: 2026-03-23
```

---

## Customization (Optional - Not Needed Now)

If you want to change anything later:

**Edit `priorities.yaml`:**
- Change time blocks
- Update project statuses
- Adjust weekly schedule

**Example:** You realize Tuesday script should be 1.5h instead of 1h
```yaml
tuesday:
  blocks:
    - time: "1.5h"
      focus: "Research + script for video"  # Now 1.5h
```

Save and next Tuesday will show the new time.

---

## Troubleshooting

**Q: "Task not found" error**
```bash
./daily_sop.py plan  # See exact task names
./daily_sop.py done 0  # Use index instead
```

**Q: No streak showing**
```bash
./daily_sop.py plan
./daily_sop.py done 0  # Do something first
./daily_sop.py streak
```

**Q: Logs got corrupted**
```bash
./daily_sop.py init --clear  # Nuclear option
```

**Q: Want to see what you did last week**
```bash
./daily_sop.py review  # Shows last 7 days
# Or open: logs/completion.json (JSON format)
```

---

## You're Ready

That's it. Go do this:

1. **Right now:**
   ```bash
   ./daily_sop.py plan
   ```

2. **Next 2 hours:**
   - Work on today's task
   - `./daily_sop.py done 0`

3. **Friday:**
   - `./daily_sop.py review`
   - Fill out `weekly_review_template.md`

4. **Keep going:**
   - Every day: `plan` + work + `done`
   - Every Friday: `review` + reflection
   - When unmotivated: `streak` to see your progress

---

## One More Thing

**This system will work IF you use it for 2 weeks.**

- Week 1: It feels weird. Stick with it.
- Week 2: You'll see the streak. Momentum builds.
- Week 3+: It becomes automatic. You won't want to break it.

The goal isn't perfection. It's consistency. 6/7 days active beats 7/7 days with no system.

**你可以的。** (You've got this.)
