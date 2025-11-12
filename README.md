# Web Summary Viewer

A simple web app that shows you summaries of web pages in a table format.

## What It Does

- Shows web page summaries in a table
- Let you search and find summaries by title, description, or summary text
- Shows links to the original web pages
- Easy to use interface

## Before You Start

You need to have these programs installed on your computer:

- **Node.js** - Get it from https://nodejs.org/
- **npm** - Comes with Node.js automatically

To check if you have them, type this in your terminal:

```bash
node --version
npm --version
```

## How to Set Up

### Step 1: Get the Project

Download or get the project folder and open it in your terminal.

### Step 2: Install Things It Needs

Open terminal in the project folder and run:

```bash
npm install
```

This downloads all the tools and libraries the app needs.

## How to Run the App

### To See It Working (Development Mode)

Type this in the terminal:

```bash
npm start
```

This will:
- Start the app on http://localhost:3000
- Open it in your web browser
- Automatically update when you make changes

### To Make It Ready for the Internet (Build)

Type this:

```bash
npm run build
```

This creates a folder called `build` with the final app ready to put online.

## Folder Structure

```
web-summary-viewer/
├── public/
│   ├── index.html          - Main web page
│   ├── web_summary.csv     - Your data file with summaries
│   ├── manifest.json       - App settings
│   └── robots.txt          - For search engines
├── src/
│   ├── App.js              - Main app code
│   ├── App.css             - App styling
│   ├── index.js            - App starter
│   ├── index.css           - Styling
│   └── reportWebVitals.js  - Performance tracker
├── build/                  - Final app (created after npm run build)
├── package.json            - App information
└── README.md              - This file
```

## How to Use the App

1. The app automatically loads your data when it starts
2. Type in the search box to find summaries
3. Click on links to visit the websites
4. Click "Refresh" button to reload the data

## Your Data File

Your `web_summary.csv` file should look like this:

```
url,title,description,summary
https://example.com,Example Title,Example Description,Example Summary
https://google.com,Google,Search Engine,A search engine for finding things
```

Put this file in the `public` folder.

## Test the App

To test if everything works:

```bash
npm test
```

## Put It on the Internet

After running `npm run build`, you can put your app online on:

- **Netlify** - Just upload the `build` folder
- **Vercel** - Connect your code and it uploads automatically
- **GitHub Pages** - Upload the `build` folder to GitHub

## Common Problems

**The app won't start:**
```bash
npm install
```
Try installing things again.

**Port 3000 is already in use:**
```bash
PORT=3001 npm start
```
Use a different port number.

**Data won't load:**
Check that `web_summary.csv` is in the `public` folder.

## What It Uses

- **React** - Makes the website interactive
- **PapaParse** - Reads CSV files
- **React Scripts** - Tools to run the app

## Questions?

If something doesn't work, check your terminal messages for errors.

---

Enjoy using Web Summary Viewer!
