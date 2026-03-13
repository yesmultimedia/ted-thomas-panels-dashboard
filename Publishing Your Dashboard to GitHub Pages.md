# Publishing Your Dashboard to GitHub Pages

This guide will walk you through publishing your password-protected Ted Thomas Panels dashboard to GitHub Pages.

## Step 1: Create a GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in to your account
2. Click the **"+"** icon in the top right corner and select **"New repository"**
3. Name your repository (e.g., `ted-thomas-panels-dashboard`)
4. Add a description: "Interactive customer panel dashboard for Ted Thomas"
5. Choose **Public** (so it's accessible via the web)
6. Check **"Add a README file"**
7. Click **"Create repository"**

## Step 2: Upload Your Files to GitHub

### Option A: Using GitHub Web Interface (Easiest)

1. In your new repository, click **"Add file"** → **"Upload files"**
2. Drag and drop or select the file: **`interactive_panels_protected.html`**
3. Add a commit message: "Add password-protected dashboard"
4. Click **"Commit changes"**

### Option B: Using Git Command Line (Recommended)

If you have Git installed on your computer:

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/ted-thomas-panels-dashboard.git
cd ted-thomas-panels-dashboard

# Copy your HTML file into the folder
cp /path/to/interactive_panels_protected.html .

# Add, commit, and push
git add interactive_panels_protected.html
git commit -m "Add password-protected dashboard"
git push origin main
```

## Step 3: Enable GitHub Pages

1. Go to your repository on GitHub
2. Click **Settings** (gear icon)
3. Scroll down to **"Pages"** section (on the left sidebar)
4. Under **"Source"**, select **"Deploy from a branch"**
5. Select **"main"** branch and **"/ (root)"** folder
6. Click **"Save"**

GitHub will now display a message: "Your site is live at: `https://YOUR_USERNAME.github.io/ted-thomas-panels-dashboard/`"

## Step 4: Access Your Dashboard

Your dashboard is now live! Share the URL with anyone:

```
https://YOUR_USERNAME.github.io/ted-thomas-panels-dashboard/interactive_panels_protected.html
```

**Password:** `tedthomas2026` (change this if you modified it in the HTML)

## Security Notes

⚠️ **Important:** This password protection is **client-side only**, meaning:
- The password is visible in the HTML source code (anyone can inspect it)
- It's suitable for casual access control, not sensitive data
- For truly sensitive data, use server-side authentication

### To Change the Password:

1. Open `interactive_panels_protected.html` in a text editor
2. Find this line (around line 160):
   ```javascript
   const DASHBOARD_PASSWORD = 'tedthomas2026';
   ```
3. Replace `'tedthomas2026'` with your desired password
4. Save the file
5. Commit and push the changes to GitHub:
   ```bash
   git add interactive_panels_protected.html
   git commit -m "Update dashboard password"
   git push origin main
   ```

## Optional: Add a README

Create a `README.md` file in your repository to document your dashboard:

```markdown
# Ted Thomas Panels Dashboard

An interactive dashboard for exploring customer personas across 8 distinct panels.

## Features
- Filter by name, panel, awareness level, skepticism, location, age, and income
- Sort by clicking column headers
- Collapsible panel sections
- Real-time statistics

## Access
Visit: https://YOUR_USERNAME.github.io/ted-thomas-panels-dashboard/interactive_panels_protected.html

Password: `tedthomas2026`

## Data
- 8 customer panels
- 96 personas
- 66,550 total records
```

## Troubleshooting

**Q: My dashboard doesn't show up after publishing**
- Wait 1-2 minutes for GitHub Pages to build and deploy
- Check that you enabled GitHub Pages in Settings
- Make sure the HTML file is in the root directory

**Q: I see a 404 error**
- Verify the file is named exactly `interactive_panels_protected.html`
- Check that the URL includes the correct filename
- Make sure you're using the correct GitHub username in the URL

**Q: The password isn't working**
- Check that you're using the exact password (case-sensitive)
- Clear your browser cache and try again
- Try in an incognito/private window

## Next Steps

- **Share the link** with stakeholders who need access
- **Monitor analytics** using GitHub's built-in traffic insights
- **Update the data** by replacing the HTML file with a new version
- **Add custom branding** by modifying the HTML title and header

---

**Need help?** Check GitHub's official documentation: https://docs.github.com/en/pages
