# DASHBOARD EDITING GUIDE

## Where to Edit Your Dashboard to Access New Pages

Your dashboard.html file has a "Your Wellness Tools" section with navigation links. Here's exactly what to edit:

---

## LOCATION IN DASHBOARD.HTML

Find this section (around line 98-165 in dashboard.html):

```html
<!-- NAVIGATION MENU -->
<div class="navigation-section">
    <h2 class="section-title">Your Wellness Tools</h2>
    <div class="navigation-grid">
```

---

## CURRENT NAVIGATION LINKS IN DASHBOARD

The navigation-grid contains these items. **Update the href attributes** to link to your new pages:

### 1. AI Counseling Link
```html
<a href="ai-counseling.html" class="nav-item">
    <h3>AI Counseling</h3>
    <p>Immediate support whenever you need it</p>
</a>
```
**CHANGE TO:** `href="ai-chat.html"` (since you already have ai-chat.html)

### 2. Counselors Link
```html
<a href="counselors.html" class="nav-item">
    <h3>Counselors</h3>
    <p>Browse licensed therapists</p>
</a>
```
✅ **Already correct!**

### 3. Available Slots Link
```html
<a href="available-slots.html" class="nav-item">
    <h3>Available Slots</h3>
    <p>Find appointment times</p>
</a>
```
✅ **Already correct!**

### 4. Appointments Link
```html
<a href="appointments.html" class="nav-item">
    <h3>Appointments</h3>
    <p>View scheduled sessions</p>
</a>
```
✅ **Already correct!**

### 5. Mood Logs Link
```html
<a href="mood-logs.html" class="nav-item">
    <h3>Mood Logs</h3>
    <p>Track your emotional patterns</p>
</a>
```
✅ **Already correct!**

### 6. Panic Logs Link
```html
<a href="panic-logs.html" class="nav-item">
    <h3>Panic Logs</h3>
    <p>Record and understand triggers</p>
</a>
```
⚠️ **You need to create this page** (optional - similar to mood-logs.html)

### 7. Journal Link
```html
<a href="journal.html" class="nav-item">
    <h3>Journal</h3>
    <p>Write your thoughts privately</p>
</a>
```
✅ **Already correct!**

### 8. Therapy Plans Link
```html
<a href="therapy-plans.html" class="nav-item">
    <h3>Therapy Plans</h3>
    <p>View your treatment roadmap</p>
</a>
```
⚠️ **You need to create this page** (optional)

### 9. Reviews Link
```html
<a href="reviews.html" class="nav-item">
    <h3>Reviews</h3>
    <p>Share your experiences</p>
</a>
```
⚠️ **You need to create this page** (optional)

### 10. Notifications Link
```html
<a href="notifications.html" class="nav-item">
    <h3>Notifications</h3>
    <p>Stay updated on your care</p>
</a>
```
✅ **Already correct!**

---

## PAGES YOU NOW HAVE

✅ **dashboard.html** - Main homepage
✅ **ai-chat.html** - AI counseling chat
✅ **counselors.html** - Browse counselors
✅ **appointments.html** - Manage appointments
✅ **available-slots.html** - Book time slots
✅ **mood-logs.html** - Track mood
✅ **journal.html** - Personal journal
✅ **notifications.html** - Notification center

---

## PAGES STILL NEEDED (Optional)

If you want ALL navigation items to work, create these additional pages using the same template:

❌ **panic-logs.html** - Similar to mood-logs.html but for panic attacks
❌ **therapy-plans.html** - View therapy treatment plans
❌ **reviews.html** - Rate and review counselors
❌ **profile.html** - User profile and settings

---

## QUICK FIX FOR DASHBOARD

**OPTION 1: Update the AI Counseling Link**

In dashboard.html, find line ~105 and change:
```html
<!-- FROM THIS: -->
<a href="ai-counseling.html" class="nav-item">

<!-- TO THIS: -->
<a href="ai-chat.html" class="nav-item">
```

**OPTION 2: Remove Unfinished Pages**

If you don't want to create the remaining pages, you can remove or comment out those nav-items:

```html
<!-- Comment out unfinished pages like this: -->
<!--
<a href="panic-logs.html" class="nav-item">
    <h3>Panic Logs</h3>
    <p>Record and understand triggers</p>
</a>
-->
```

---

## TOP NAVIGATION BAR

The header navigation bar appears on every page. It currently has:

```html
<ul class="nav-links">
    <li><a href="dashboard.html">Dashboard</a></li>
    <li><a href="ai-chat.html">AI Chat</a></li>
    <li><a href="appointments.html">Appointments</a></li>
    <li><a href="profile.html">Profile</a></li>
</ul>
```

All these links work except `profile.html` (which you'd need to create).

---

## SUMMARY - WHAT WORKS NOW

With the 5 new pages I created, you can now access:

1. **Dashboard** → All features
2. **AI Chat** → Full chat interface
3. **Counselors** → Browse therapists
4. **Appointments** → Manage sessions (upcoming & past)
5. **Available Slots** → Book new appointments
6. **Mood Logs** → Track daily mood
7. **Journal** → Personal diary
8. **Notifications** → All alerts & updates

All pages use your custom green (#264414) and blue (#A7C7E4) color scheme!

---

## FILE STRUCTURE

Make sure all files are in the same directory:
```
your-project-folder/
├── dashboard.html
├── ai-chat.html
├── counselors.html
├── appointments.html
├── available-slots.html
├── mood-logs.html
├── journal.html
├── notifications.html
├── mindcare-style.css
├── page-style.css
└── 123.jpg (your image)
```

---

## TESTING

1. Open dashboard.html in your browser
2. Click on each navigation item in "Your Wellness Tools"
3. The 8 pages listed above should all work!
4. Any pages not created yet will show a "Page not found" error

---

Need more pages? Just ask and I'll create them following the same template!
