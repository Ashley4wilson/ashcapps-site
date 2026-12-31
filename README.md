# AshCapps Media website

The website for AshCapps Media LLC, hosted on GitHub Pages at https://ashcappsmedia.com.

The old address, ashcapps.co, only forwards to this site. Keep that domain registered, because old links, emails and printed items still use it.

## How to edit a page

1. Click the page you want to change (index.html is the home page).
2. Click the pencil icon at the top right.
3. Change the words between the tags. Leave anything inside < > alone.
4. Click "Commit changes". The site updates in about a minute.

Every change is saved in the history, so any edit can be undone.

## Pages

- index.html: home page
- services.html: all services on one page. When a service is added, dropped or renamed, change its card here too
- start-a-nonprofit.html: nonprofit setup page. The IRS processing times in its questions were copied from irs.gov on December 30, 2026, and go out of date
- government-contracts.html: government contract readiness page
- research.html: research library
- grant-writing-for-beginners.html: Grant Writing Classes for Beginners guide. Its class prices were checked December 30, 2026
- choose-a-nonprofit-name.html: How to Choose a Nonprofit Name guide, step 1 of 8 for starting a nonprofit. The eight step pages link to each other. Linked from start-a-nonprofit.html and the Services menu
- choose-a-nonprofit-board.html: How to Choose a Nonprofit Board guide, step 2 of 8 for starting a nonprofit
- nonprofit-mission-statement.html: How to Write a Nonprofit Mission and Purpose guide, step 3 of 8 for starting a nonprofit
- nonprofit-articles-of-incorporation.html: How to File Nonprofit Articles of Incorporation guide, step 4 of 8 for starting a nonprofit
- nonprofit-ein.html: How to Get an EIN for a Nonprofit guide, step 5 of 8 for starting a nonprofit
- nonprofit-bylaws.html: Nonprofit Bylaws and Your First Board Meeting guide, step 6 of 8 for starting a nonprofit
- apply-for-501c3-status.html: How to Apply for 501(c)(3) Status guide, step 7 of 8 for starting a nonprofit
- charity-registration.html: Charity Registration: Before You Ask for Donations guide, step 8 of 8 for starting a nonprofit
- grant-writer-cost.html: How Much Does a Grant Writer Cost guide. Its prices were checked December 30, 2026
- florida-fish-guide.html: Can I Eat the Fish I Catch in Florida guide. Its lookup reads florida-fish-data.js, copied from the Florida Department of Health's search tool and 2021 guide on December 30, 2026. Check both again if the state changes its limits
- subminimum-wage.html: Who Can Legally Pay Less Than Minimum Wage guide. Its lookup reads subminimum-wage-data.js, a copy of the Labor Department's list dated December 1, 2026. The department puts out a new list every month
- join-a-government-board.html: How to Join a Government Board guide
- nonprofit-board-members.html: What Does a Nonprofit Board Member Do guide
- how-nonprofits-work.html: How Nonprofits Work and How to Read a 990 guide. The IRS filing limits and due dates were checked December 30, 2026
- reporting-guide.html: Why Reporting Matters guide. Its 34 places to report, deadlines and numbers were checked December 30, 2026. The research page, home page and llms.txt repeat that count
- civic-toolkit.html: The Civic Toolkit, a searchable list of public record sources
- call.html: ashcappsmedia.com/call, the free-call booking page (with booking.js and booking.css). book-call.js opens the same booking in a side panel on every other page. Hours and days off are set in the private "Booking settings" Google Sheet, which also holds the script that books the calls. Its address is in booking.js
- tiktok.html: ashcappsmedia.com/tiktok, opens links.html with a label so Google Analytics can count visits from TikTok
- my-visits.html: ashcappsmedia.com/my-visits, open it once in a browser to leave that browser out of Google Analytics
- thanks-toolkit.html and thanks-launchpad.html: pages buyers see after checkout

## Phones

- phone.css and phone.js only act on screens under 700 pixels wide. They shorten long pages: sections in the Civic Toolkit and the water quality brief open with a tap, and the home page shows three quotes and a "Show more" button. A search or a link to a closed section opens it.
- fonts.css and the fonts folder hold the site's two fonts, so pages do not wait for another website.

## Menu and footer

The menu and the links at the bottom are the same on every page. To change it, ask Claude, or edit the lists at the top of tools/build-menu.js and run `node tools/build-menu.js`. menu.css sets how it looks and menu.js opens and closes it.

## Safety check

tools/site-check.js runs by itself when Claude saves or publishes changes. It stops course codes, readable copies of paid courses, secret keys, documents, broken links and off-brand wording from going out. It does not run when you edit a page on GitHub with the pencil icon.
