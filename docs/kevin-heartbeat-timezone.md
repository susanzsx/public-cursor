# Kevin heartbeat: why “next run” can look earlier than “now” (Beijing)

When your local wall clock is **Beijing (CST, UTC+8)**—for example **2026-03-20 08:47**—you may still see a **“next run”** time that appears **earlier** on the same calendar day or even “in the past.” That is usually **not** a logical contradiction; it is almost always one of the following:

## 1. Mixed time zones (most common)

- The scheduler or database stores **UTC** (or another zone).
- The UI shows **next run** in **UTC** or **browser local** while you are mentally comparing to **Beijing**.
- Example: **00:47 UTC** on March 20 is **08:47 CST** the same day—but if one label is UTC and another is CST without clear badges, the **numeric clock** can look “wrong.”

**What to do:** Confirm every timestamp’s zone (UTC vs `Asia/Shanghai`). Convert explicitly before comparing.

## 2. “Last completed” vs “next scheduled”

- Some dashboards show **last run** and **next run** on adjacent lines.
- It is easy to read **last run** as if it were **next run**, especially if sorting is by time ascending.

**What to do:** Verify the column/header says **next** (scheduled), not **last** (completed).

## 3. Interval + anchor (rounding to a past slot)

- If the job runs **every N minutes** from a fixed anchor (e.g. hour boundary in **server** time), the computed **next** fire time can be **before** your “mental now” in your zone for a few seconds, or the UI may show the **previous** slot until refresh.

**What to do:** Refresh; check server timezone and cron/interval definition.

## 4. Stale client data

- The page may show an **old** next-run prediction until the next poll.

**What to do:** Hard refresh or wait for the next API poll cycle.

---

**Bottom line:** Compare times only after normalizing to **one** timezone (recommend **UTC internally**, **Asia/Shanghai** for display to you). If everything is in the same zone and “next” is still strictly before “now,” treat it as a **bug** in scheduling or display and capture a screenshot with visible timezone labels.
