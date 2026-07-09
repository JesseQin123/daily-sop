# Daily SOP System - Implementation Guide for Jesse Qin

## What You're Getting

A complete Standard Operating Procedure system to handle your 2-4 hours/day of side-project work with:
- Structured daily themes (no decision paralysis)
- Mood-adaptive task options
- Consistency tracking (streaks)
- Weekly review process
- Integration with Linear and your actual work

## Files Included

### Core System
1. **daily_sop.py** (12 KB)
   - CLI application with 5 commands
   - Reads from priorities.yaml
   - Logs to logs/completion.json
   - No database needed, pure file-based

2. **priorities.yaml** (5.7 KB)
   - Your weekly schedule template
   - Project priorities and status
   - Operating rules (非常重要)
   - Mood framework (high/normal/low energy)
   - Metrics you're tracking

3. **logs/** (directory)
   - Auto-generated completion.json tracks daily tasks
   - Simple JSON format, human-readable

### Documentation
4. **QUICKSTART.md** (6.6 KB)
   - 5-minute setup guide
   - Most common commands
   - Real command output examples
   - **START HERE if you're in a hurry**

5. **README.md** (12 KB)
   - Comprehensive guide
   - All commands documented
   - Philosophy and principles
   - Customization help
   - Troubleshooting section

6. **weekly_review_template.md** (4.5 KB)
   - Fill-in form for Friday reviews
   - 10 sections covering all aspects
   - Copy this each Friday with date

7. **example_review_2026-03-21.md** (6.9 KB)
   - Completed example showing what a good review looks like
   - Based on realistic Solo Unicorn/ClipMarts work
   - Reference for how detailed to be

### Setup
8. **requirements.txt**
   - pip install -r requirements.txt
   - Only 3 dependencies: click, rich, pyyaml

9. **IMPLEMENTATION.md** (this file)
   - What you're getting and why
   - Setup steps
   - First week guidance
   - Common adjustments

---

## Installation (5 minutes)

### Step 1: Install Python Dependencies

```bash
cd /path/to/daily_sop
pip install -r requirements.txt
```

This installs:
- **click**: CLI framework
- **rich**: Beautiful terminal output
- **pyyaml**: Config file parsing

### Step 2: Make Script Executable (Optional but recommended)

```bash
chmod +x daily_sop.py
```

Then you can run:
```bash
./daily_sop.py plan
```

Instead of:
```bash
python3 daily_sop.py plan
```

### Step 3: Verify Installation

```bash
./daily_sop.py --help
```

You should see:
```
Usage: daily_sop.py [OPTIONS] COMMAND [ARGS]...

  Daily SOP System - Stay consistent, build momentum

Options:
  --help  Show this message and exit.

Commands:
  done    Mark task as complete
  init    Initialize or reset the SOP system
  plan    Show today's plan with time blocks
  review  Show weekly summary
  streak  Show current consistency streak
```

---

## First Week Setup

### Day 1 (Today)
1. Run `./daily_sop.py plan` to see today's theme
2. Pick ONE task from the list
3. Work for the allocated time (e.g., 2 hours)
4. Run `./daily_sop.py done 0` to mark it complete
5. That's it for today

**Time investment:** 5 minutes (4:55 actual work + 5 min setup)

### Days 2-7
1. Every morning: `./daily_sop.py plan`
2. Execute today's theme
3. Mark complete: `./daily_sop.py done` (by index or task name)
4. That's all that's required

**Time investment per day:** 2-5 minutes

### Friday Evening
1. Run `./daily_sop.py review` to see the week
2. Copy `weekly_review_template.md` → `reviews/2026-03-23.md` (use today's date)
3. Open and fill it out (15-45 minutes depending on detail)
4. Save

**Time investment:** 1 hour (10 min review command, 50 min reflection + documentation)

---

## The 5 Commands You Need

### 1. `plan` - What do I work on today?

```bash
./daily_sop.py plan
```

**Shows:**
- Today's day-of-week
- Theme (e.g., "产品开发日 - ClipMarts Sprint")
- Time blocks with focus areas
- Your current streak
- Reminder about Linear issues

**Use:** Every morning, 30 seconds

**Output includes:**
- ✅ Today's specific focus
- 📊 How many tasks you have
- 🔥 Your consistency streak
- 📝 Remember to close 1 Linear issue

---

### 2. `done` - I finished a task

```bash
./daily_sop.py done 0                      # By index (first task)
./daily_sop.py done 1                      # By index (second task)
./daily_sop.py done --task "ClipMarts"     # By task name
./daily_sop.py done -t "video"             # Partial name match
```

**Does:**
- Records task completion
- Updates your daily progress
- Contributes to streak

**Use:** Immediately after finishing a task block, 10 seconds

---

### 3. `review` - Weekly summary

```bash
./daily_sop.py review
```

**Shows:**
- Last 7 days of activity
- How many days you worked
- Total tasks completed
- Consistency percentage
- Reminder to fill out template

**Use:** Every Friday, 30 seconds

**Output:**
- Table of Mon-Sun with status
- Summary stats
- Next review date

---

### 4. `streak` - Motivation check

```bash
./daily_sop.py streak
```

**Shows:**
- 🔥 Streak count with fire emojis
- Last active day
- Motivation message

**Use:** When you need motivation or about to skip a day

---

### 5. `init` - System initialization

```bash
./daily_sop.py init              # Verify setup is good
./daily_sop.py init --clear      # DANGER: Delete all logs
```

**Use:** First time setup or if something broke

---

## Customization Guide

### Don't customize the first 2 weeks

Get comfortable with the system as-is first. The default is designed for your current situation.

### After 2 weeks, you can customize:

#### 1. Change focus of a day

Edit `priorities.yaml`, find the day, change the `focus` field:

```yaml
monday:
  theme: "产品开发日 - ClipMarts Sprint"
  blocks:
    - time: "2h"
      focus: "NEW FOCUS HERE"      # Change this line
      type: "deep_work"
```

#### 2. Add more time if you have it

```yaml
products:
  weekly_hours: 8   # Change to 12 if you have more time
```

#### 3. Adjust time blocks

```yaml
tuesday:
  blocks:
    - time: "1.5h"        # Changed from 1h
      focus: "Research + script for video"
    - time: "0.5h"        # Add new block
      focus: "Community engagement"
```

#### 4. Change project status

```yaml
projects:
  - name: "ClipMarts"
    status: "MVP live, users onboarding"  # Update this when things change
```

**No need to change code - just YAML configuration.**

---

## Your Operating Rules (Non-Negotiable)

These are in `priorities.yaml` under `rules:`. They exist for a reason:

1. **一次只做一件事，完成再开下一个**
   - One thing at a time
   - No context switching
   - Close before opening

2. **每天至少完成 1 个 Linear issue**
   - Minimum 1/day, better 1-2/day
   - Keeps momentum flowing
   - Prevents endless planning

3. **不开新项目，直到 ClipMarts 有第一个付费用户**
   - No new projects until ClipMarts first paid user
   - Protects focus
   - Prevents distraction
   - Forces execution instead of exploration

4. **内容创作用 pipeline 工具，不手动重复**
   - Automate content distribution
   - Use scheduling tools
   - Don't manually post to 5 platforms

5. **每周五必须做 weekly review**
   - Mandatory reflection
   - Prevents burnout surprise
   - Builds insight over time

---

## Integration with Your Existing Tools

### Linear

The system doesn't replace Linear - it guides you to it:

```
./daily_sop.py plan
→ See today is "产品开发日 - ClipMarts Sprint"
→ Open Linear ClipMarts project
→ Pick a P0 issue to work on
→ Create GitHub branch from Linear
→ Work for 2 hours
→ Commit and close issue
./daily_sop.py done 0
```

### GitHub

No changes needed. Just create branches from Linear as usual.

Tip: Include reference in commits:
```bash
git commit -m "feat: onboarding flow (daily_sop: clipmarts)"
```

### Content Tools

Use your existing setup:
- TubeBuddy or similar for video scheduling
- Buffer or HubSpot for social scheduling
- ConvertKit for newsletters

Just mark tasks done when you do them:
```bash
./daily_sop.py done --task "video"
```

### Email

Mark done after you send:
```bash
./daily_sop.py done --task "newsletter"
```

---

## Expected Outcomes

### Week 1
- Learn the rhythm of the daily command
- Get comfortable with the commands
- Complete 3-4 days of tasks (you'll miss some)

### Week 2
- Hit 5-6 days active
- Start seeing the streak
- Momentum begins
- Friday review shows real progress

### Week 3+
- Streak becomes the thing you don't want to break
- 6-7 days active becomes normal
- You're shipping weekly
- Weekly reviews show patterns in your energy/productivity

### Month 1
- ClipMarts has more users/revenue progress
- Solo Unicorn Platform is progressing
- Content is consistent (2 videos/week)
- You have a clear understanding of your best working patterns

### Month 2-3
- ClipMarts approaching first paying user
- Solid 6/7 day consistency
- Energy patterns are clear (best productivity times)
- You can predict and plan around mood/energy

---

## Common Mistakes to Avoid

### ❌ Don't: Abandon the system on low-energy days

**Wrong:** Feel tired → skip the day → lose streak

**Right:** Feel tired → do community work (30 min) → keep streak alive

Low-energy days still count. Just do lighter tasks.

### ❌ Don't: Add too many tasks per day

**Wrong:** Add 5 tasks to Monday because you're excited

**Right:** Keep 1-2 focused blocks, do more if you finish early

Decision fatigue is real. Keep it simple.

### ❌ Don't: Skip Friday review

**Wrong:** "I'll do it next Friday"

**Right:** Lock in 1 hour Friday, do it, move on

The weekly review is where the real learning happens.

### ❌ Don't: Change the system too fast

**Wrong:** After 3 days, rewrite the whole thing

**Right:** Run for 2 weeks as-is, then customize

The default is designed for your situation. Give it time.

### ❌ Don't: Use this to track Kamiwaza work

**Wrong:** Add work hours to this system

**Right:** Keep work separate, this is side-project only

The 2-4 hours/day is OUTSIDE work hours. Keep it clean.

---

## When Things Break

### "I forgot to log something"

That's okay. It's gone. Move on.

The purpose is consistency going forward, not perfection in the past.

### "I want to reset everything"

```bash
./daily_sop.py init --clear
```

This deletes all logs. Use only if truly broken.

### "Today's schedule is wrong"

Edit `priorities.yaml`:

```yaml
monday:
  theme: "NEW THEME"
  blocks:
    - time: "NEW TIME"
      focus: "NEW FOCUS"
```

Reload command works immediately.

### "Commands aren't showing output"

Check:
1. Are you in the right directory?
2. Did you install requirements.txt?
3. Is Python 3.7+?

```bash
cd /path/to/daily_sop
pip install -r requirements.txt
python3 daily_sop.py plan
```

---

## Next Actions (Right Now)

### In the next 30 minutes:

1. ✅ Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. ✅ Make executable:
   ```bash
   chmod +x daily_sop.py
   ```

3. ✅ See today's plan:
   ```bash
   ./daily_sop.py plan
   ```

4. ✅ Pick the first task, work on it

5. ✅ Mark complete:
   ```bash
   ./daily_sop.py done 0
   ```

### This Friday:

1. ✅ Run review:
   ```bash
   ./daily_sop.py review
   ```

2. ✅ Copy template with date
3. ✅ Fill out all 10 sections
4. ✅ Save

### This Sunday:

1. ✅ Reflect on the first week
2. ✅ Decide: Keep using or adjust?

**Tip:** By day 3, you'll either be in love or hating it. Either way, commit to 2 weeks before deciding to quit.

---

## The Real Goal

This system isn't about perfect productivity.

It's about:
- **Consistency** > Intensity
- **Showing up** > Perfect execution
- **Shipping** > Perfecting
- **Momentum** > Mood

You have mood swings and inconsistent energy. That's normal for side projects.

This system turns that into data and structure, instead of guilt and paralysis.

**Two weeks in, you'll be shipping more than the entire past year.**

---

## Support Files Location

All files are in: `/sessions/wizardly-intelligent-heisenberg/mnt/dev/tools/daily_sop/`

```
daily_sop/
├── daily_sop.py                    ← Main script
├── priorities.yaml                 ← Edit if needed
├── weekly_review_template.md       ← Copy for Friday review
├── example_review_2026-03-21.md    ← Reference example
├── QUICKSTART.md                   ← 5-min guide
├── README.md                       ← Full documentation
├── IMPLEMENTATION.md               ← This file
├── requirements.txt                ← pip install
└── logs/
    └── completion.json             ← Auto-generated
```

---

## Questions?

- **"How do I customize?"** → See Customization Guide above
- **"What if I miss a day?"** → Keep going, streak resets but you keep working
- **"How detailed should reviews be?"** → See example_review_2026-03-21.md
- **"Can I do more than planned?"** → Yes, always. Mark as done then keep going.
- **"Can I do less?"** → Yes, but try to do at least 30 min something

---

## Final Thought

This system works because it:

1. **Removes decisions** - Know what to do each day
2. **Adapts to mood** - Different tasks for different energy
3. **Builds momentum** - Streaks are addictive
4. **Enables shipping** - Focus on completion, not perfection
5. **Creates insight** - Weekly reviews show patterns

Your biggest constraint is 2-4 hours/day, inconsistent, mood-dependent.

This system **works within that constraint instead of fighting it.**

Use it for 2 weeks, then decide if it works.

**你可以的。** (You've got this.)

---

**Created:** March 23, 2026
**For:** Jesse Qin, Kamiwaza + Solo Unicorn Club
**Goal:** Ship ClipMarts first paying user, maintain consistent momentum
