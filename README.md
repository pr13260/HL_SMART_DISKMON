# Smartmon - SMART Monitor

## Reqirements
- lsblk ( should be in most kernels unless you have something like lfs) ( DOCS: https://www.man7.org/linux/man-pages/man8/lsblk.8.html )
- smartctl (install https://github.com/smartmontools/smartmontools )
- openrouter KEY (free tier is more than enough)

## Rename .env.example to .env and put your values 
- go enjoy


## for people who plan to deploy it and run via cron
- edit line 106 and 111 in aihandler.py to a place you can acess 
- best if you can create a seprate account for AI creds 
