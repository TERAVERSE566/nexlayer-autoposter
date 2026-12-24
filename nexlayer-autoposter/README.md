# NexLayer auto-poster (one-time setup)
1. In Windsor.ai, connect @nexlayer.infotech (Business or Creator account).
2. Windsor.ai > Settings > API Access: turn on write actions and copy your API key.
3. On github.com create a PUBLIC repo and upload everything here, including the .github folder.
   (If .github does not upload, use Add file > Create new file, name it .github/workflows/post.yml, paste the contents.)
4. Repo Settings > Secrets and variables > Actions: add secret WINDSOR_API_KEY.
   If the account ID shown in Windsor.ai differs from nexlayer.infotech, add variable IG_ACCOUNT with that ID.
5. Test: Actions > Daily Instagram story > Run workflow, day 1. This posts live.

Posts ads 1-14 from 25 Dec 2026 to 7 Jan 2027 at about 7:30 PM IST. GitHub may run a few minutes late.
Never put the API key in a file.
