# Daily SOP System - Jesse Qin

A practical CLI-based Standard Operating Procedure system designed for mood-driven, side-project productivity. Built to handle inconsistent energy levels while maintaining consistency across multiple projects.

## The Problem This Solves

You have:
- 2-4 hours/day available (inconsistent, mood-driven)
- 3 major lines of work (Kamiwaza, ClipMarts, Solo Unicorn)
- A history of oscillating between sprints and stagnation
- No reliable routine or execution system

This SOP system is designed to:
- **Give structure without rigidity** - Adapt to your mood, not fight it
- **Reduce decision fatigue** - Know what to do each day
- **Build momentum** - Track streaks and celebrate consistency
- **Handle mood swings** - Different tasks for different energy levels
- **Ship products** - Stay focused on ClipMarts first-user milestone

## Quick Start

### 1. Install Dependencies

```bash
pip install click rich pyyaml
```

### 2. Make Script Executable

```bash
chmod +x daily_sop.py
```

### 3. View Today's Plan

```bash
./daily_sop.py plan
```

This shows:
- Today's theme and time blocks
- What to focus on
- Current consistency streak
- Remember: 1 Linear issue minimum

### 4. Mark Tasks Complete

```bash
./daily_sop.py done 0          # Mark first task as done
./daily_sop.py done --task "ClipMarts"  # Mark by name
```

### 5. Weekly Review (Every Friday)

```bash
./daily_sop.py review
```

Then open `weekly_review_template.md` and fill it out.

### 6. Check Your Streak

```bash
./daily_sop.py streak
```

---

## System Architecture

### File Structure

```
daily_sop/
├── daily_sop.py              # Main CLI script
├── priorities.yaml           # Your configuration (edit this!)
├── weekly_review_template.md # Weekly review form
├── README.md                 # This file
└── logs/
    └── completion.json       # Auto-generated, tracks your progress
```

### How It Works

1. **priorities.yaml** defines your weekly schedule theme
2. **daily_sop.py** reads the theme for today (e.g., Monday = ClipMarts day)
3. You execute the day's tasks and mark them complete with `done`
4. Progress is logged in `logs/completion.json`
5. Every Friday, run `review` to see weekly progress
6. Fill out `weekly_review_template.md` for deeper reflection

---

## Weekly Schedule

### Overview

| Day | Theme | Focus | Hours |
|-----|-------|-------|-------|
| **Monday** | 产品开发日 | ClipMarts sprint | 2h |
| **Tuesday** | 内容创作日 | Script + community | 2h |
| **Wednesday** | 产品开发日 | Solo Unicorn | 2h |
| **Thursday** | 视频制作日 | Record + publish | 2h |
| **Friday** | 社群 + 回顾 | Engagement + review | 2h |
| **Saturday** | 灵活安排 | Overflow/flex | 2-4h |
| **Sunday** | 休息 + 灵感 | Light work | 1-2h |

**Total: ~14-16h/week, split across your 2-4h daily availability**

### Why This Structure?

- **Theme-based days** reduce decision-making
- **Alternating product/content** prevents burnout
- **Friday review** locks in accountability
- **Weekend flexibility** adapts to mood
- **One Linear issue/day minimum** keeps momentum

---

## Commands Reference

### `plan` - Show Today's Tasks

```bash
./daily_sop.py plan
```

**Output:**
- Today's theme
- Time blocks with focus areas
- Current progress
- Consistency streak
- Reminder about Linear issues

**Use this:** Every morning to see what to work on

---

### `done` - Mark Task Complete

```bash
./daily_sop.py done 0                    # By index
./daily_sop.py done --task "ClipMarts"   # By name
./daily_sop.py done -t "video"           # Partial match
```

**What it does:**
- Marks task as complete in today's log
- Updates your daily progress
- Contributes to your consistency streak

**Use this:** After you finish a task block

---

### `review` - Weekly Summary

```bash
./daily_sop.py review
```

**Output:**
- Last 7 days activity
- Days active / total
- Tasks completed
- Consistency percentage
- Next week's review date

**Use this:** Every Friday to see your week at a glance

---

### `streak` - Consistency Tracker

```bash
./daily_sop.py streak
```

**Output:**
- Current streak count with 🔥 emojis
- Last active day
- Motivation message

**Use this:** To stay motivated and see your momentum

---

### `init` - Initialize System

```bash
./daily_sop.py init              # Verify setup
./daily_sop.py init --clear      # Reset logs (⚠️ DANGER)
```

**Use this:** First-time setup or hard reset

---

## Mood-Driven Adjustments

The system is built to adapt to your energy:

### When You're HIGH ENERGY 🚀

**Focus on:**
- ClipMarts GTM execution
- Major feature development
- Record multiple videos at once
- Push toward first paying user

**Time allocation:**
- 70% products, 30% content

**Linear issues:**
- Tackle harder problems
- Spike on new features

---

### When You're NORMAL 💪

**Follow the weekly schedule exactly**
- Monday: ClipMarts work
- Tuesday: Content script
- Wednesday: Solo Unicorn
- Thursday: Video production
- Friday: Review + planning

**Time allocation:**
- 60% products, 40% content

---

### When You're LOW ENERGY 😴

**Don't skip - just do lighter work:**
- Respond to community (社群回复)
- Organize existing content
- Plan next week
- Review Linear issues
- Email + admin tasks

**Time allocation:**
- 30% products, 70% content

**Key insight:** A low-energy day with 30 minutes of community work beats no day at all. Build consistency, not intensity.

---

## Three Operating Principles

### 1. One Thing at a Time

Never multitask. Each time block has ONE focus area. Finish it, then move to the next.

### 2. Linear Issue Every Day

You must complete at least 1 Linear issue daily. This keeps momentum and prevents context-switching paralysis.

### 3. No New Projects Until ClipMarts Has First Paying User

This is your north star. All decisions flow through this filter.

**Current milestone:** Get first ClipMarts paying user

---

## Weekly Review (Friday, 1 hour)

Every Friday, dedicate 1 hour to review. Use `weekly_review_template.md`.

### Quick Version (15 min)

```bash
./daily_sop.py review
```

### Deep Version (1 hour)

1. Open `weekly_review_template.md`
2. Fill out each section:
   - What you shipped
   - What you didn't (and why)
   - Linear issues completed
   - Content published
   - Revenue/metrics update
   - Top 3 priorities for next week
   - Energy/mood reflection
   - One thing to improve

3. Save as `reviews/2026-03-23.md` (date-based)
4. Use insights to adjust next week's plan

---

## Your Metrics

### Daily
- ✅ At least 1 Linear issue completed

### Weekly
- 🎬 2 videos published
- 📦 Shipping progress on Solo Unicorn
- 💰 ClipMarts: tracking toward first paying user
- 👥 Community: active daily check-in

### Monthly
- 📈 Consistency: 5+ days/week with tasks
- 🔥 Streak: maintaining momentum
- 💪 Product velocity: shipped features
- 📊 Metrics tracking: energy vs. output

---

## How to Customize

### Edit `priorities.yaml` to:

1. **Change weekly schedule**
   - Adjust time blocks
   - Swap focus areas
   - Add/remove days

2. **Update projects**
   - Change Linear projects
   - Add new focus areas
   - Update status

3. **Adjust weekly hours**
   - Increase products hours if pushing hard
   - Increase content if community is growing
   - Realistic based on actual availability

4. **Add new projects** (but remember: no new projects until ClipMarts first user!)

### Example: You Have More Time

```yaml
products:
  weekly_hours: 12  # Increase from 8
  # Now you can do more ClipMarts work
```

### Example: Content is Growing

```yaml
content:
  weekly_hours: 6   # Increase from 4
  # Add more video content
```

---

## Troubleshooting

### "Task not found" when marking done

Make sure you're using the exact task focus or correct index.

```bash
./daily_sop.py plan   # See today's tasks
./daily_sop.py done 0 # Mark first one
```

### No streak showing

You haven't logged any completed tasks yet. Run:

```bash
./daily_sop.py plan
./daily_sop.py done 0
```

### Need to reset everything

```bash
./daily_sop.py init --clear
# Be careful - this deletes all logs!
```

### Want to see what happened last week

```bash
./daily_sop.py review
# Shows last 7 days of activity
```

---

## Pro Tips

1. **Run `plan` first thing in morning**
   - Sets your day's focus
   - Takes 2 minutes
   - Prevents decision paralysis

2. **Run `done` immediately after task**
   - Captures momentum
   - Updates progress in real-time
   - Builds psychological win

3. **Friday review is non-negotiable**
   - 1 hour on Friday evening
   - Reflects on energy patterns
   - Plans next week with data
   - Prevents burnout surprises

4. **Check your streak Friday**
   - Celebrate consistency
   - See if you're on track
   - Motivate yourself for next week

5. **Use low-energy days strategically**
   - Respond to community (30 min)
   - Organize assets (30 min)
   - Plan next week (30 min)
   - Still counts as "active"

6. **Protect Wednesday**
   - Best deep-work day
   - Solo Unicorn gets best energy
   - No meetings, no distractions

---

## Integration Points

### With Linear

Link your daily tasks to Linear issues:

```bash
./daily_sop.py plan
# See "ClipMarts development"
# → Open Linear ClipMarts project
# → Pick a P0 issue to work on
# → Create GitHub branch from Linear
# → Work for 2 hours
# → Close Linear issue
./daily_sop.py done 0
```

### With GitHub

Commit to repos while working through daily tasks:

```bash
git commit -m "feat: clipmarts onboarding flow (daily_sop: clipmarts)"
```

### With Content Tools

Use your existing pipeline:

```bash
# Tuesday: research + script
./daily_sop.py done --task "script"

# Thursday: record + edit + publish
./daily_sop.py done --task "record"
./daily_sop.py done --task "publish"
```

---

## Philosophy

This SOP is built on these principles:

### 1. **Consistency Over Intensity**
- 30 minutes every day beats 4 hours once a week
- Your streak matters more than any single day

### 2. **Mood is Data, Not Excuse**
- Low-energy days are real and planned for
- Different energy = different tasks, not no tasks
- Track mood to optimize yourself over time

### 3. **Shipping is the Metric**
- Finished is better than perfect
- ClipMarts' first user matters more than perfect code
- Solo Unicorn V1 ships before perfecting V0

### 4. **Structure Enables Freedom**
- Clear daily themes reduce decision fatigue
- Knowing the routine frees up mental energy
- You can break structure when needed, but structure is the default

### 5. **Accountability is Quiet**
- No public tracking, no shame
- Logs are private
- The goal is **intrinsic motivation through visibility**

---

## Getting Started Today

1. **Right now:**
   ```bash
   cd /path/to/daily_sop
   ./daily_sop.py plan
   ```

2. **Next 30 minutes:**
   - Pick the first task on today's plan
   - Do it (no multitasking)
   - Run `./daily_sop.py done 0`

3. **Friday:**
   - Run `./daily_sop.py review`
   - Open and fill `weekly_review_template.md`
   - Plan next week

4. **Keep going:**
   - `plan` each morning
   - `done` after each task
   - `review` each Friday
   - `streak` when you need motivation

---

## Questions?

The system is simple by design. If something feels complicated, you're using it wrong. It should take:
- 2 minutes to see today's plan
- 30 seconds to mark a task done
- 1 hour to do weekly review

That's it. Now go ship something.

**你可以的。** (You've got this.)
