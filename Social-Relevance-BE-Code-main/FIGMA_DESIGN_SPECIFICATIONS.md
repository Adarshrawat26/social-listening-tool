# 🎨 Social Relevance Dashboard - Figma Design Specifications

## 📋 Project Overview

**Application Name:** Social Relevance Dashboard  
**Type:** Web-based Analytics Dashboard  
**Purpose:** Monitor and analyze social media trends, news articles, and public sentiment around social issues  
**Target Users:** Government officials, policy makers, researchers, social activists  
**Platform:** Web (Desktop-first, Mobile-responsive)

---

## 🎯 Core Features to Design

### 1. **Real-time Dashboard** (Primary Screen)
- Live data feed showing latest tweets and news
- KPI cards with metrics
- Search functionality
- Filter options by keyword, date, location
- Data visualization (charts, graphs)

### 2. **News Analytics Section**
- News article cards with thumbnails
- Keyword-based filtering
- Sentiment analysis display
- Geographic distribution
- Trending topics

### 3. **Twitter Analytics Section**
- Twitter profile analytics
- Tweet feed display
- Engagement metrics
- User profile cards
- Timeline visualization

### 4. **AI Chatbot Interface**
- Chat window/panel
- Message bubbles
- Quick action buttons
- Context-aware suggestions

### 5. **Search & Filter System**
- Global search bar
- Advanced filter panel
- Saved searches
- Recent searches

---

## 🎨 Design System

### Color Palette

#### Primary Colors
```
Primary Blue: #1E88E5
- Use for: Primary buttons, links, headers
- RGB: 30, 136, 229
- Hover: #1976D2

Primary Dark: #0D47A1
- Use for: Navigation bar, footer, emphasis
- RGB: 13, 71, 161

Primary Light: #E3F2FD
- Use for: Backgrounds, cards hover states
- RGB: 227, 242, 253
```

#### Secondary Colors
```
Success Green: #4CAF50
- Use for: Positive metrics, success messages
- RGB: 76, 175, 80

Warning Orange: #FF9800
- Use for: Warnings, moderate sentiment
- RGB: 255, 152, 0

Error Red: #F44336
- Use for: Errors, negative sentiment
- RGB: 244, 67, 54

Info Cyan: #00BCD4
- Use for: Information messages, highlights
- RGB: 0, 188, 212
```

#### Neutral Colors
```
Background: #F5F7FA
- Use for: Main background
- RGB: 245, 247, 250

Surface White: #FFFFFF
- Use for: Cards, panels, modal backgrounds
- RGB: 255, 255, 255

Text Primary: #212121
- Use for: Main text content
- RGB: 33, 33, 33

Text Secondary: #757575
- Use for: Secondary text, labels
- RGB: 117, 117, 117

Text Tertiary: #BDBDBD
- Use for: Disabled text, placeholders
- RGB: 189, 189, 189

Border Color: #E0E0E0
- Use for: Dividers, card borders
- RGB: 224, 224, 224
```

#### Accent Colors (for data visualization)
```
Chart Color 1: #FF6B6B (Red)
Chart Color 2: #4ECDC4 (Teal)
Chart Color 3: #45B7D1 (Blue)
Chart Color 4: #FFA07A (Orange)
Chart Color 5: #98D8C8 (Green)
Chart Color 6: #F7DC6F (Yellow)
```

### Typography

#### Font Family
```
Primary Font: Inter (Google Fonts)
- Body text, UI elements
- Fallback: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif

Secondary Font: Poppins (Google Fonts)
- Headings, titles
- Fallback: "Helvetica Neue", Arial, sans-serif

Monospace Font: 'Roboto Mono' (Google Fonts)
- Code, data values, timestamps
- Fallback: 'Courier New', monospace
```

#### Font Sizes & Weights

**Headings:**
```
H1 (Page Title): 32px / 400px, Bold (700), Letter-spacing: -0.5px
H2 (Section Title): 24px / 320px, Semi-Bold (600), Letter-spacing: -0.3px
H3 (Card Title): 20px / 28px, Semi-Bold (600), Letter-spacing: -0.2px
H4 (Subsection): 18px / 26px, Medium (500), Letter-spacing: 0
H5 (Label Header): 16px / 24px, Medium (500), Letter-spacing: 0
H6 (Small Header): 14px / 20px, Medium (500), Letter-spacing: 0.25px
```

**Body Text:**
```
Body Large: 16px / 24px, Regular (400)
Body Regular: 14px / 20px, Regular (400)
Body Small: 12px / 18px, Regular (400)
Body Tiny: 10px / 16px, Regular (400)
```

**UI Elements:**
```
Button Large: 16px, Semi-Bold (600)
Button Regular: 14px, Semi-Bold (600)
Button Small: 12px, Semi-Bold (600)
Input Text: 14px, Regular (400)
Label: 12px, Medium (500), All-caps, Letter-spacing: 0.5px
Caption: 12px, Regular (400)
Badge: 11px, Semi-Bold (600)
```

### Spacing System

**Base Unit: 8px**

```
Spacing Scale:
xs:  4px  (0.5 × base)
sm:  8px  (1 × base)
md:  16px (2 × base)
lg:  24px (3 × base)
xl:  32px (4 × base)
2xl: 48px (6 × base)
3xl: 64px (8 × base)
4xl: 96px (12 × base)
```

**Component Spacing:**
```
Card Padding: 24px (lg)
Button Padding: 12px 24px (md horizontal, lg vertical)
Input Padding: 12px 16px
Section Margin: 48px (2xl)
Element Gap: 16px (md)
Grid Gap: 24px (lg)
```

### Border Radius

```
Small: 4px (buttons, badges, small elements)
Medium: 8px (cards, inputs, panels)
Large: 12px (modals, large cards)
XLarge: 16px (special containers)
Round: 50% (avatars, icon buttons)
```

### Shadows

```
Shadow Small (cards, buttons):
box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.24);

Shadow Medium (elevated cards, dropdowns):
box-shadow: 0 3px 6px rgba(0,0,0,0.15), 0 2px 4px rgba(0,0,0,0.12);

Shadow Large (modals, important elements):
box-shadow: 0 10px 20px rgba(0,0,0,0.15), 0 3px 6px rgba(0,0,0,0.10);

Shadow Focus (input focus, interactive elements):
box-shadow: 0 0 0 3px rgba(30,136,229,0.15);
```

---

## 📐 Layout Specifications

### Grid System

```
Container Max-Width: 1440px
Grid Columns: 12 columns
Column Gap: 24px
Side Margins: 80px (desktop), 40px (tablet), 20px (mobile)
```

### Breakpoints

```
Mobile: 320px - 767px
Tablet: 768px - 1023px
Desktop: 1024px - 1439px
Large Desktop: 1440px+
```

### Header (Top Navigation)

```
Height: 64px (desktop), 56px (mobile)
Background: #0D47A1 (Primary Dark)
Position: Fixed (sticky on scroll)

Elements:
- Logo (left): 180px × 32px
- Navigation Menu (center): Text links with 32px padding
- Search Bar (center-right): 400px width
- User Profile (right): 40px avatar + dropdown
- Notifications Icon (right): 24px icon with badge
```

### Sidebar Navigation (Optional)

```
Width: 240px (expanded), 64px (collapsed)
Background: #FFFFFF
Border: 1px solid #E0E0E0 (right side)
Position: Fixed left

Elements:
- Menu items: 40px height, 16px icon, 14px text
- Active state: #E3F2FD background, #1E88E5 left border (4px)
- Hover state: #F5F7FA background
- Collapse button (bottom): 40px × 40px
```

### Main Content Area

```
Padding: 32px (desktop), 20px (mobile)
Background: #F5F7FA
Min-height: calc(100vh - 64px - 80px) [viewport - header - footer]
```

### Footer

```
Height: 80px
Background: #212121
Color: #FFFFFF
Padding: 24px

Elements:
- Copyright text (left)
- Links (center): Privacy, Terms, Contact
- Social media icons (right): 24px × 24px
```

---

## 🎴 Component Specifications

### 1. KPI Cards

```
Dimensions: 
- Width: Flexible (min 240px, grows with grid)
- Height: 120px
- Padding: 20px
- Border-radius: 8px
- Background: #FFFFFF
- Shadow: Shadow Small

Layout:
┌─────────────────────────┐
│ ICON [24×24]    TITLE   │ ← 12px font, #757575
│                         │
│ VALUE                   │ ← 32px font, #212121, Bold
│                         │
│ ↑ CHANGE +12.5%        │ ← 14px font, #4CAF50
└─────────────────────────┘

States:
- Default: White background
- Hover: Subtle lift with Shadow Medium
- Loading: Skeleton animation
```

### 2. Data Cards (News/Twitter)

```
Dimensions:
- Width: Flexible (min 320px)
- Height: Auto (min 280px)
- Padding: 20px
- Border-radius: 8px
- Background: #FFFFFF
- Border: 1px solid #E0E0E0

Layout:
┌─────────────────────────────────┐
│ [Thumbnail Image] 100% × 160px  │
├─────────────────────────────────┤
│ Category Badge   Date           │ ← 12px, top-right
│                                 │
│ Title (2 lines max)             │ ← 18px, #212121, Bold
│                                 │
│ Description (3 lines max)       │ ← 14px, #757575
│                                 │
│ Tags: [tag1] [tag2] [tag3]     │ ← 12px badges
│                                 │
│ [Metrics] 👁 123  💬 45  ❤️ 67  │ ← Bottom
└─────────────────────────────────┘

States:
- Default: White background
- Hover: Shadow Medium, slight lift
- Selected: #E3F2FD background, #1E88E5 border
```

### 3. Search Bar

```
Dimensions:
- Width: 400px (desktop), 100% (mobile)
- Height: 40px
- Border-radius: 20px (pill shape)
- Background: rgba(255,255,255,0.15)
- Border: 1px solid rgba(255,255,255,0.3)

Layout:
┌────────────────────────────┐
│ 🔍  Search keywords...  [×]│
└────────────────────────────┘
  ↑              ↑         ↑
 Icon      Placeholder  Clear

States:
- Default: Semi-transparent
- Focus: #FFFFFF background, Shadow Focus
- Active: Dropdown with recent searches
- Filled: Show clear button (×)
```

### 4. Buttons

**Primary Button:**
```
Dimensions: height 40px, padding 12px 24px
Background: #1E88E5
Color: #FFFFFF
Border-radius: 4px
Font: 14px, Semi-Bold

States:
- Default: #1E88E5
- Hover: #1976D2, Shadow Small
- Active: #0D47A1
- Disabled: #BDBDBD, cursor not-allowed
- Loading: [Spinner icon] inside
```

**Secondary Button:**
```
Dimensions: Same as primary
Background: transparent
Color: #1E88E5
Border: 1px solid #1E88E5

States:
- Default: Outlined
- Hover: #E3F2FD background
- Active: #1E88E5 background, #FFFFFF text
- Disabled: #BDBDBD border and text
```

**Icon Button:**
```
Dimensions: 40px × 40px (square or circle)
Background: transparent
Border-radius: 50% (circular) or 4px (square)

States:
- Default: transparent
- Hover: #F5F7FA background
- Active: #E3F2FD background
```

### 5. Form Inputs

**Text Input:**
```
Dimensions: 
- Height: 40px
- Width: 100% (responsive)
- Padding: 12px 16px
- Border-radius: 4px
- Border: 1px solid #E0E0E0
- Font: 14px Regular

Layout:
┌─────────────────────────┐
│ Label                   │ ← 12px, #757575, above input
├─────────────────────────┤
│ Input text here...      │ ← 14px, #212121
└─────────────────────────┘
  Helper text or error      ← 12px, #757575 or #F44336

States:
- Default: #E0E0E0 border
- Focus: #1E88E5 border, Shadow Focus
- Error: #F44336 border, error message below
- Disabled: #F5F7FA background, #BDBDBD text
- Success: #4CAF50 border, checkmark icon
```

**Dropdown Select:**
```
Same as text input, with:
- Chevron down icon (right): 20px
- Dropdown menu: White background, Shadow Large
- Options: 40px height, hover #F5F7FA
- Selected option: #E3F2FD background
```

### 6. Data Table

```
Structure:
┌──────────┬──────────┬──────────┬──────────┐
│ Header 1 │ Header 2 │ Header 3 │ Actions  │ ← 40px height
├──────────┼──────────┼──────────┼──────────┤
│ Cell 1.1 │ Cell 1.2 │ Cell 1.3 │ [···]    │ ← 48px height
│ Cell 2.1 │ Cell 2.2 │ Cell 2.3 │ [···]    │
└──────────┴──────────┴──────────┴──────────┘

Styling:
- Header: #F5F7FA background, #212121 text, 12px Bold
- Rows: #FFFFFF background, #212121 text, 14px Regular
- Hover: #F5F7FA background
- Selected: #E3F2FD background
- Border: 1px solid #E0E0E0 (horizontal only)
- Padding: 12px 16px per cell
```

### 7. Charts & Graphs

**Line Chart:**
```
Dimensions: Flexible width, 300px height
Elements:
- Grid lines: #E0E0E0, 1px
- Axes: #757575, 12px
- Line: 2px stroke, colors from Chart Colors
- Data points: 6px radius circles
- Tooltip: White background, Shadow Large
- Legend: Bottom, 12px, horizontal
```

**Bar Chart:**
```
Dimensions: Flexible width, 300px height
Bar styling:
- Width: Auto (based on data points)
- Spacing: 8px between bars
- Border-radius: 4px (top corners)
- Gradient: Optional, top-to-bottom
- Label: 12px, centered above bar
```

**Pie/Donut Chart:**
```
Dimensions: 200px × 200px
Elements:
- Segment colors: From Chart Colors palette
- Stroke: 2px white between segments
- Center value (donut): 24px, Bold
- Legend: Right side, 12px
- Label: Percentage, 12px, Bold, white text
```

### 8. Modal Dialog

```
Dimensions:
- Small: 400px width
- Medium: 600px width
- Large: 800px width
- Height: Auto, max 80vh
- Border-radius: 12px
- Background: #FFFFFF
- Shadow: Shadow Large

Layout:
┌──────────────────────────────┐
│ Header (56px height)         │
│ Title [×] Close button       │
├──────────────────────────────┤
│                              │
│         Content Area         │
│      (Scrollable if long)    │
│                              │
├──────────────────────────────┤
│ Footer (64px height)         │
│              [Cancel] [Save] │
└──────────────────────────────┘

Backdrop: rgba(0,0,0,0.5)
Animation: Fade + Scale (300ms ease)
```

### 9. Toast Notifications

```
Dimensions:
- Width: 360px (desktop), 90% (mobile)
- Height: Auto (min 60px)
- Padding: 16px
- Border-radius: 8px
- Position: Top-right corner, 20px from edges

Types:
┌────────────────────────┐
│ [i] Info message       │ ← #00BCD4 left border (4px)
└────────────────────────┘

┌────────────────────────┐
│ [✓] Success message    │ ← #4CAF50 left border
└────────────────────────┘

┌────────────────────────┐
│ [!] Warning message    │ ← #FF9800 left border
└────────────────────────┘

┌────────────────────────┐
│ [✗] Error message      │ ← #F44336 left border
└────────────────────────┘

Animation: Slide-in from right, auto-dismiss after 5s
```

### 10. Chatbot Interface

```
Dimensions:
- Width: 360px (desktop sidebar) or full-screen (mobile)
- Height: 600px (desktop), 100vh (mobile)
- Border-radius: 8px (desktop), 0 (mobile)
- Background: #FFFFFF
- Shadow: Shadow Large

Layout:
┌─────────────────────────────┐
│ [<] AI Assistant       [×]  │ ← Header 56px
├─────────────────────────────┤
│                             │
│  [User bubble]              │ ← Right-aligned
│    Message text...          │   #1E88E5 bg
│    10:23 AM                 │   #FFFFFF text
│                             │
│              [AI bubble]    │ ← Left-aligned
│         Response text...    │   #F5F7FA bg
│         [Quick action]      │   #212121 text
│         [Quick action]      │
│         10:23 AM            │
│                             │
│ [Typing indicator: ···]     │
│                             │
├─────────────────────────────┤
│ [Type message...] [Send →] │ ← Footer 64px
└─────────────────────────────┘

Message bubble:
- Max-width: 75%
- Padding: 12px 16px
- Border-radius: 16px
- Font: 14px Regular
- Timestamp: 12px, #757575
```

### 11. Filter Panel

```
Dimensions:
- Width: 280px (desktop sidebar)
- Height: Full viewport height
- Padding: 24px
- Background: #FFFFFF
- Border: 1px solid #E0E0E0 (right side)

Layout:
┌──────────────────────┐
│ Filters          [×] │ ← Header
│                      │
│ KEYWORD             │ ← Section label
│ [Search input]      │
│                      │
│ DATE RANGE          │
│ From: [calendar]    │
│ To: [calendar]      │
│                      │
│ CATEGORY            │
│ □ News              │
│ □ Twitter           │
│ □ Blogs             │
│                      │
│ SENTIMENT           │
│ ○ Positive          │
│ ○ Neutral           │
│ ○ Negative          │
│                      │
│ [Clear] [Apply]     │ ← Footer buttons
└──────────────────────┘

Mobile: Slide-in drawer from right
```

### 12. Loading States

**Skeleton Loader:**
```
- Background: #F5F7FA
- Pulse animation: #E0E0E0
- Border-radius: Match component
- Duration: 1.5s infinite
```

**Spinner:**
```
- Size: 24px (small), 40px (medium), 64px (large)
- Color: #1E88E5
- Stroke-width: 3px
- Animation: Rotate 360deg, 1s linear infinite
```

**Progress Bar:**
```
- Height: 4px
- Background: #E0E0E0
- Progress: #1E88E5
- Border-radius: 2px
- Animation: Determinate or indeterminate
```

---

## 📱 Screen Layouts

### 1. Dashboard Home (Main Screen)

```
┌────────────────────────────────────────────────┐
│ [Logo]  Dashboard  Analytics  [Search]  [User]│ ← Header
├────────────────────────────────────────────────┤
│                                                │
│  Dashboard Overview                    [Filter]│
│                                                │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐            │
│  │KPI 1│ │KPI 2│ │KPI 3│ │KPI 4│            │ ← KPI Cards
│  └─────┘ └─────┘ └─────┘ └─────┘            │
│                                                │
│  ┌────────────────┐  ┌───────────────────┐   │
│  │                │  │                   │   │
│  │  Line Chart    │  │   Pie Chart       │   │ ← Charts
│  │                │  │                   │   │
│  └────────────────┘  └───────────────────┘   │
│                                                │
│  Latest Updates                        [View]  │
│  ┌────────┐ ┌────────┐ ┌────────┐           │
│  │ Card 1 │ │ Card 2 │ │ Card 3 │           │ ← News Cards
│  │        │ │        │ │        │           │
│  └────────┘ └────────┘ └────────┘           │
│                                                │
└────────────────────────────────────────────────┘
```

### 2. News Analytics Page

```
┌────────────────────────────────────────────────┐
│ [Logo]  Dashboard  Analytics  [Search]  [User]│
├────────────────────────────────────────────────┤
│ News Analytics                                 │
│                                                │
│ ┌──────────┐                                  │
│ │ Filters  │  [Search bar]           [Export] │
│ │          │                                  │
│ │ Keyword  │  ┌────────┐ ┌────────┐ ┌──────┐│
│ │ Date     │  │        │ │        │ │      ││
│ │ Sentiment│  │ News 1 │ │ News 2 │ │News 3││
│ │ Location │  │        │ │        │ │      ││
│ │          │  └────────┘ └────────┘ └──────┘│
│ │ [Apply]  │                                  │
│ │          │  ┌────────┐ ┌────────┐ ┌──────┐│
│ │          │  │        │ │        │ │      ││
│ │          │  │ News 4 │ │ News 5 │ │News 6││
│ │          │  │        │ │        │ │      ││
│ │          │  └────────┘ └────────┘ └──────┘│
│ │          │                                  │
│ │          │  [Load More]                     │
│ └──────────┘                                  │
└────────────────────────────────────────────────┘
```

### 3. Twitter Analytics Page

```
┌────────────────────────────────────────────────┐
│ [Logo]  Dashboard  Analytics  [Search]  [User]│
├────────────────────────────────────────────────┤
│ Twitter Analytics                              │
│                                                │
│ ┌───────────────────────────────────────────┐ │
│ │ Profile: @Username         [Follow Stats] │ │
│ │ └─ Avatar, Name, Bio, Metrics             │ │
│ └───────────────────────────────────────────┘ │
│                                                │
│ ┌──────────────┐  ┌─────────────────────┐    │
│ │Timeline Graph│  │ Engagement Metrics  │    │
│ └──────────────┘  └─────────────────────┘    │
│                                                │
│ Recent Tweets                                  │
│ ┌─────────────────────────────────────────┐  │
│ │ [Avatar] @username · 2h                 │  │
│ │ Tweet text content here...              │  │
│ │ 👁 123  💬 45  🔄 67  ❤️ 89            │  │
│ └─────────────────────────────────────────┘  │
│                                                │
│ ┌─────────────────────────────────────────┐  │
│ │ [Avatar] @username · 5h                 │  │
│ │ Another tweet text...                   │  │
│ │ 👁 234  💬 56  🔄 78  ❤️ 90            │  │
│ └─────────────────────────────────────────┘  │
└────────────────────────────────────────────────┘
```

### 4. Search Results Page

```
┌────────────────────────────────────────────────┐
│ [Logo]  Dashboard  Analytics  [Search]  [User]│
├────────────────────────────────────────────────┤
│ Search results for "Chhattisgarh"              │
│                                                │
│ ┌─ Tabs ────────────────────────────────────┐ │
│ │ [All] [News] [Twitter] [Trends]           │ │
│ └───────────────────────────────────────────┘ │
│                                                │
│ 1,234 results · Last updated 2 min ago        │
│                                                │
│ ┌─────────────────────────────────────────┐  │
│ │ 📰 News Article Title                   │  │
│ │ Short description or excerpt...         │  │
│ │ Source · 2 hours ago · Positive         │  │
│ └─────────────────────────────────────────┘  │
│                                                │
│ ┌─────────────────────────────────────────┐  │
│ │ 🐦 @Username                            │  │
│ │ Tweet content about the search term...  │  │
│ │ 3 hours ago · 123 likes · 45 retweets  │  │
│ └─────────────────────────────────────────┘  │
│                                                │
│ [Load More Results]                            │
└────────────────────────────────────────────────┘
```

### 5. Chatbot (Sidebar or Overlay)

```
Desktop (Right Sidebar):
┌────────────────────────┬─────────────┐
│                        │ AI Chat [×] │
│                        ├─────────────┤
│  Main Dashboard        │             │
│  Content Area          │  Chat       │
│                        │  Messages   │
│                        │  Area       │
│                        │             │
│                        │             │
│                        ├─────────────┤
│                        │ [Input] [→] │
└────────────────────────┴─────────────┘

Mobile (Full Screen):
┌────────────────────────┐
│ [<] AI Chat       [×]  │
├────────────────────────┤
│                        │
│    Chat Messages       │
│    Area                │
│                        │
│                        │
├────────────────────────┤
│ [Type message...] [→]  │
└────────────────────────┘
```

---

## 🎭 States & Interactions

### Loading States
- **Skeleton screens** for initial page load
- **Spinner** for button actions
- **Progress bar** for file uploads
- **Shimmer effect** on loading cards

### Empty States
```
┌───────────────────────┐
│                       │
│    [Empty Icon]       │
│    96px × 96px        │
│                       │
│  No data available    │ ← 20px, #212121
│  Try adjusting your   │ ← 14px, #757575
│  search criteria      │
│                       │
│   [Action Button]     │
│                       │
└───────────────────────┘
```

### Error States
```
┌───────────────────────┐
│    [Error Icon]       │
│    96px × 96px        │
│    #F44336            │
│                       │
│  Oops! Something      │
│  went wrong           │
│                       │
│  Error message here   │ ← 14px, #757575
│                       │
│   [Try Again]         │
└───────────────────────┘
```

### Hover Effects
- **Cards:** Lift with shadow increase
- **Buttons:** Background color darkens slightly
- **Links:** Underline appears
- **Icons:** Scale to 110%, color change

### Active/Selected States
- **Navigation:** Left border + background color
- **Cards:** Border color changes
- **Buttons:** Background darkens more
- **Inputs:** Blue border + shadow

### Animations
- **Page transitions:** Fade (200ms)
- **Modal open/close:** Fade + Scale (300ms)
- **Drawer slide:** Slide from side (250ms)
- **Dropdown:** Slide down (200ms)
- **Toast:** Slide in from right (250ms)
- **Loading:** Pulse for skeleton, rotate for spinner

---

## 📊 Data Visualization Guidelines

### Chart Colors
Use the Chart Colors palette in order for multiple data series.

### Accessibility
- All charts must have text alternatives
- Color shouldn't be the only indicator (use patterns/shapes)
- Minimum contrast ratio 4.5:1 for text on charts

### Tooltips
```
Background: #212121
Color: #FFFFFF
Padding: 8px 12px
Border-radius: 4px
Font: 12px Regular
Shadow: Shadow Medium
Arrow: 4px triangle pointing to data
```

### Data Labels
- Position: Above bars/points
- Font: 12px Semi-Bold
- Color: #212121
- Show only if space allows (hide on mobile)

---

## ♿ Accessibility Requirements

### Color Contrast
- Text on background: Minimum 4.5:1 ratio
- Large text (18px+): Minimum 3:1 ratio
- Interactive elements: Minimum 3:1 ratio

### Focus Indicators
- All interactive elements must have visible focus state
- Focus color: #1E88E5 with 3px outline
- Skip to main content link at top

### Keyboard Navigation
- Tab order follows visual flow
- Enter/Space activates buttons
- Escape closes modals/dropdowns
- Arrow keys navigate lists

### Screen Reader Support
- All images have alt text
- ARIA labels for icon buttons
- Role attributes for custom components
- Live regions for dynamic content

### Text
- Minimum 14px for body text
- Line height minimum 1.5
- Paragraph width max 80 characters
- Resizable up to 200% without breaking layout

---

## 📱 Responsive Design Guidelines

### Mobile (320px - 767px)
- Single column layout
- Stacked KPI cards
- Hamburger menu for navigation
- Full-width search bar
- Cards at 100% width with 16px margin
- Touch targets minimum 44px × 44px
- Bottom navigation for primary actions

### Tablet (768px - 1023px)
- 2-column layout for cards
- Collapsible sidebar
- Search bar in header
- KPI cards in 2×2 grid
- Charts resize to container width

### Desktop (1024px+)
- Multi-column layouts
- Persistent sidebar
- Hover states active
- KPI cards in 4-column row
- Charts side-by-side
- Maximum content width 1440px

---

## 🎯 Priority Features for MVP

### Must Have (Phase 1)
1. Dashboard with KPI cards
2. News article list with filters
3. Twitter feed display
4. Search functionality
5. Responsive layout (mobile + desktop)

### Should Have (Phase 2)
6. Charts and data visualization
7. Chatbot interface
8. Advanced filters
9. Export functionality
10. User profile/settings

### Nice to Have (Phase 3)
11. Real-time updates
12. Saved searches
13. Customizable dashboard
14. Dark mode
15. Collaborative features

---

## 📝 Design Checklist

### Before Starting Design
- [ ] Review all specifications
- [ ] Set up design system in Figma
- [ ] Create color styles
- [ ] Create text styles
- [ ] Set up spacing grid (8px)
- [ ] Create reusable components

### During Design
- [ ] Use consistent spacing
- [ ] Follow color palette
- [ ] Maintain typography hierarchy
- [ ] Add component states (hover, active, disabled)
- [ ] Include loading states
- [ ] Design empty states
- [ ] Design error states
- [ ] Check accessibility (contrast, focus)

### Before Handoff
- [ ] Create all screen layouts
- [ ] Design mobile responsive versions
- [ ] Add annotations for interactions
- [ ] Include micro-interactions notes
- [ ] Specify animation timings
- [ ] Export assets in required formats
- [ ] Create style guide document
- [ ] Review with stakeholders

---

## 🔗 Assets & Resources

### Icons
- **Library:** Material Icons or Heroicons
- **Size:** 16px, 20px, 24px, 32px
- **Style:** Outline for most, Solid for emphasis
- **Color:** Inherit from parent or use icon-specific color

### Images
- **News thumbnails:** 16:9 ratio, min 320×180px
- **Profile avatars:** Square, min 80×80px
- **Logos:** SVG format, maintain aspect ratio
- **Illustrations:** Consistent style, use brand colors

### Placeholder Text
- Use Lorem Ipsum or real content examples
- Show realistic data in mockups
- Include edge cases (very long text, no data)

---

## 📤 Deliverables

### Figma Files
1. **Design System Library**
   - Colors, Typography, Spacing
   - Components library
   - Icons set

2. **Desktop Screens**
   - Dashboard home
   - News analytics
   - Twitter analytics
   - Search results
   - Settings/Profile

3. **Mobile Screens**
   - Mobile versions of all desktop screens
   - Navigation drawer
   - Modal dialogs

4. **Component States**
   - All interaction states
   - Loading states
   - Empty states
   - Error states

5. **Prototypes**
   - User flow for main tasks
   - Interactive prototype for key screens
   - Micro-interactions examples

### Documentation
- Style guide PDF
- Component specs document
- Interaction notes
- Asset export guide

---

## 🎓 Design Best Practices

1. **Consistency is key** - Use design system components
2. **White space matters** - Don't overcrowd the UI
3. **Hierarchy guides eyes** - Use size, weight, color to create hierarchy
4. **Mobile-first approach** - Design for smallest screen first
5. **Accessibility always** - Design for all users from the start
6. **Performance matters** - Consider image sizes and loading
7. **Test with real data** - Use realistic content, not just Lorem Ipsum
8. **Iterate based on feedback** - Design is never "done"

---

## 📞 Contact & Collaboration

For questions or clarifications during design:
- Backend specifications: See API_ENDPOINTS.md
- Technical constraints: Check with development team
- Content requirements: Verify data types and structure
- Brand guidelines: Confirm colors and logo usage

---

**Good luck with your design! 🎨✨**

This specification should give you everything you need to create a comprehensive, detailed design in Figma. If you need more specific details about any section, feel free to ask!
