# Website rules

Read this before changing any page. These are the choices already made for this site.

## Voice

- Say "we" for the company. Research pages with a byline can say "I" or use Ashley's name.
- The firm is boutique. Do not call it small.
- Use plain words. Explain a government term the first time a page uses it (SAM.gov, UEI, H-2B, 990).
- No em dashes.
- Do not promise results. Say "apply for grants", not "win grants".
- After a free call, the wording is "if we're a good fit, you get a written proposal".

## Names for free and paid things

- Free pages go under Research. Do not call that section, or its menu, "guides".
- What we sell is called courses, ebooks and templates, and lives in the Shop.
- Free pages about grants (readiness quiz, what a grant writer costs, beginner classes) sit with the Grants service.
- The home page tells one story with one next step, the free 15-minute call. Order: the promise, how the call works, the food pantry story, which service fits, the readiness quiz, why Ashley started the firm, what people say, the Thursday grants email.
- The About page is written in the first person, in Ashley's own voice, with Ashley's own photos in `img/about/`. Every photo there is cropped, has no location data, and has a description. Family members are not named.
- Buttons to the grant readiness quiz say "See if you're ready for grants". Do not call it the "free grant quiz". It is not a link in the header. It has its own section on the home page and stays in the footer.

## Settled facts

- Over 25 years of nonprofit experience.
- The company name in text is AshCapps Media. Keep LLC on the copyright line and in the legal pages.
- Free calls are 15 minutes. Every "Book a free call" button links to https://ashcappsmedia.com/call. On our own pages, book-call.js opens that link in a panel that slides out at the side of the same page, so write the link as `href="/call"` with no `target`.
- The $750 research report includes a 30-minute call.
- The Start a nonprofit page does not show a setup price.
- Checking out nonprofits for funders is not a service.
- New York Lifestyles stays listed as press, without a link.
- LA Times, The Sunday Times and the Daily Mail are credited as writers who came on Ashley's tours, not as outlets that ran a story.
- The free grants email goes out on Thursdays through Substack.

## Privacy

- Never put a phone number or personal email address on the site.
- Shop support is the one email address the site may show, and only on the shop, course and thank-you pages. It appears when someone presses the button that sales.js adds to `<span class="s-support">`. Do not type it into a page, because spam bots collect addresses from pages.
- Keep client names private.
- This repository is public. Anything saved here, on any branch, can be read by anyone.

## Buttons, forms and the menu

- Buttons show a navy outline with a light gap when someone reaches them with the keyboard.
- Borders on form boxes are #7C8894 or darker.
- The phone menu keeps keyboard focus inside it until it closes, then returns to the menu button.
- Edit the menu and footer in tools/build-menu.js, then run `node tools/build-menu.js`. Do not edit it by hand on a page.

## Accessibility

The site is built to WCAG 2.1 AA, the standard the Justice Department uses for government websites under the ADA.

- Every picture has a plain description, or an empty one if it is only decoration.
- Text is at least 4.5 to 1 against its background, or 3 to 1 for large text.
- A table or box that scrolls sideways can be reached with the keyboard (`tabindex="0" role="region"` and a label).
- A video has captions, and a written version of what it shows sits next to it.
- PDFs we give out have tags, a title, a language and bookmarks if they are long.

## Before publishing

- Run `node tools/site-check.js`.
- The page list is in README.md.
- The live site publishes from the main branch, about two minutes after a merge.
