# How to Open Project Folder in VS Code

## Method 1: Using File Menu (Easiest)

### Step 1: Click File Menu
1. Look at the **top menu bar** in VS Code
2. Click **"File"** (first item in the menu)

### Step 2: Click Open Folder
1. In the dropdown menu, click **"Open Folder..."**
2. A file picker dialog will open

### Step 3: Paste Path in Address Bar
1. Look at the **top of the file picker dialog**
2. You'll see an **address bar** (shows current folder path)
3. **Click in that address bar** (it will highlight)
4. **Paste** this path: `C:\Users\NEW\tourist guide plan`
5. Press **Enter**

### Step 4: Select the Folder
1. The dialog will show the contents of that folder
2. You should see `backend`, `frontend` folders
3. Click **"Select Folder"** button at the bottom

---

## Method 2: Using Keyboard Shortcut

1. Press **`Ctrl+K`** then **`Ctrl+O`** (press them one after another)
2. File picker opens
3. **Click in the address bar** at the top
4. **Paste**: `C:\Users\NEW\tourist guide plan`
5. Press **Enter**
6. Click **"Select Folder"**

---

## Method 3: Navigate Manually (If Paste Doesn't Work)

1. Click **"Open Folder"** in VS Code
2. In the left sidebar of the file picker, click **"This PC"**
3. Double-click **"Local Disk (C:)"**
4. Double-click **"Users"**
5. Double-click **"NEW"**
6. Click on **"tourist guide plan"** folder
7. Click **"Select Folder"**

---

## Visual Guide: Where to Paste

When the file picker opens, you'll see:

```
┌─────────────────────────────────────────┐
│ [Address Bar: C:\Users\NEW\...]  ← PASTE HERE
├─────────────────────────────────────────┤
│ This PC                                 │
│   Desktop                               │
│   Documents                             │
│   Downloads                             │
│   ...                                   │
└─────────────────────────────────────────┘
```

**Click in the address bar at the top, then paste the path!**

---

## After Opening Folder

Once the folder is open, you should see in VS Code's **left sidebar (Explorer)**:

```
📁 tourist guide plan
  📁 .vscode
  📁 backend
  📁 frontend
  📄 README.md
  📄 .gitignore
  ...
```

---

## Troubleshooting

### "Path not found"
- Make sure you copied the entire path: `C:\Users\NEW\tourist guide plan`
- Check for typos
- Try navigating manually (Method 3)

### "Access Denied"
- Make sure the folder exists
- Try running VS Code as Administrator

### Still Can't Find It?
- Open File Explorer (Windows key + E)
- Navigate to `C:\Users\NEW\tourist guide plan`
- Right-click the folder → "Open with Code"

---

## Quick Checklist

- [ ] Click "File" menu
- [ ] Click "Open Folder..."
- [ ] Click in the address bar (top of dialog)
- [ ] Paste: `C:\Users\NEW\tourist guide plan`
- [ ] Press Enter
- [ ] Click "Select Folder"
- [ ] See folders in VS Code Explorer sidebar

