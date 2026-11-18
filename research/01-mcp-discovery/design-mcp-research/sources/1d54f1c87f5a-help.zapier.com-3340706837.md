<!-- SOURCE_URL: https://help.zapier.com/hc/en-us/articles/19220226086797-What-is-replay -->
<!-- TITLE: What is replay? – Zapier -->
<!-- PAGE_DATE:  -->
<!-- FETCHED_VIA: crawl4ai-local -->
<!-- HTTP_STATUS: 200 -->

[Skip to main content](https://help.zapier.com/hc/en-us/articles/19220226086797-What-is-replay#main-content)
On a paid plan? [Book a free live session](https://scheduler.zoom.us/zapier-support/ngz-onboarding?utm_source=ngz_help_center&utm_campaign=ngz_onboarding) with a Zapier expert for help building your first Next Gen Zap →
[ ![Go to the Zapier Help Center Homepage](https://help.zapier.com/hc/theming_assets/01JZR2ZJJSQRPA5S61CETQ26BJ) ![Go to the Zapier Help Center Homepage](https://help.zapier.com/hc/theming_assets/01JZR2ZJGCERZQKAE2ZRG4KEDP) ](https://help.zapier.com/hc/en-us "Home")
[My Requests](https://help.zapier.com/hc/en-us/requests)
[ My Requests  ](https://help.zapier.com/hc/en-us/requests)
[ Contact Support Contact Support ](https://zapier.com/app/get-help)
  * [ Sign in ](https://help.zapier.com/hc/en-us/signin?return_to=https%3A%2F%2Fhelp.zapier.com%2Fhc%2Fen-us%2Farticles%2F19220226086797-What-is-replay "Opens a dialog")


  1. [Zapier](https://help.zapier.com/hc/en-us)
  2. [Zap workflows](https://help.zapier.com/hc/en-us/categories/14013973271565-Zap-workflows)
  3. [Zap history](https://help.zapier.com/hc/en-us/sections/14037659123853-Zap-history)


# What is replay?
Updated 5 months ago
After your Zap runs, you may be able to re-run it. This is helpful when your Zap errors or when you want to edit your Zap and re-run it using previous data. Learn how to [set up replay](https://help.zapier.com/hc/en-us/articles/8496241726989-Replay-Zap-runs).
![miscEye icon](https://cdn.zapier.com/storage/photos/335619ab6472fe1fefab18d493cb39bf.png) Note
Zapier will attempt to replay your Zap workflows but cannot guarantee that they will be successful.
[Replay errored Zap workflows](https://help.zapier.com/hc/en-us/articles/19220226086797-What-is-replay#tab-content-20) [Replay entire Zap run](https://help.zapier.com/hc/en-us/articles/19220226086797-What-is-replay#tab-content-21)
## Replay errored Zap workflows
[Zap history](https://help.zapier.com/hc/en-us/articles/8496291148685) will display one of eleven [statuses](https://help.zapier.com/hc/en-us/articles/20505304170637-Review-Zap-run-statuses) for each step in your workflow. If an action step fails due to an [errored status](https://help.zapier.com/hc/en-us/articles/20505304170637-Review-Zap-run-statuses#h_01HD20969HPZ01ENM30NQR79X5), you can replay it manually or automatically from your [Zap History](https://help.zapier.com/hc/en-us/articles/8496291148685).
Example
For the following Zap:
  * Trigger: User submits a form.
  * Action: Send an email.
  * Action: Add a spreadsheet row.


If the Zap triggers and successfully sends the email, but fails to add the spreadsheet row, when you replay the Zap, Zapier will:
  * Not replay the trigger.
  * Not replay the email step.
  * Attempt to add a spreadsheet row again.


### Manual replay
With manual replay, you must initiate a replay yourself. When you do, Zapier will replay all steps that stop due to an [errored status](https://help.zapier.com/hc/en-us/articles/20505304170637-Review-Zap-run-statuses#h_01HD20969HPZ01ENM30NQR79X5). The Zap run will have a _playing_ status when Zapier attempts to replay it.
![miscEye icon](https://cdn.zapier.com/storage/photos/335619ab6472fe1fefab18d493cb39bf.png) Note
On the Free plan, manual replay is only available for Zap runs with an errored status. To manually replay Zap runs with other statuses, such as on hold, you need a [paid plan](https://zapier.com/app/billing/plans).
Learn more about how to [manually replay steps](https://help.zapier.com/hc/en-us/articles/8496241726989#h_01H9KDY333ZEHNDSHKEVVBN61B).
Available on plans:
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Free
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Professional
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Team
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Enterprise
### Autoreplay
If you enable autoreplay, Zapier will replay your Zap workflows automatically. You can enable autoreplay account-wide for all Zap workflows in your account, or on a per-Zap basis. Learn more about how to [enable autoreplay](https://help.zapier.com/hc/en-us/articles/8496241726989#h_01H9KDDTA16928Y0HE3JVNZF3F).
Available on plans:
![A grey X](https://cdn.zapier.com/storage/photos/b6b88934aaa06abf874adf600aa39b02.png)
Free
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Professional
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Team
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Enterprise
#### What happens when Autoreplay runs?
  * Steps autoreplay will attempt: 
    * Zapier will replay all steps that stop due to an [errored status](https://help.zapier.com/hc/en-us/articles/20505304170637-Review-Zap-run-statuses#h_01HD20969HPZ01ENM30NQR79X5). The Zap run will have a _playing_ status when Zapier attempts to replay it.
    * The Zap run will have a _scheduled_ status until Zapier completes all autoreplay attempts.
    * You can still manually replay a failed action if autoreplay has already scheduled another run.
  * Zapier will attempt to replay the step up to 5 times.
  * Error notifications: 
    * Zapier will not send any error notification emails until the final autoreplay attempt fails.
    * Any [Zapier Manager](https://help.zapier.com/hc/en-us/articles/8496310892301#add-zapier-manager-as-a-trigger) Zap workflows that are connected to the Zap will not trigger until the final autoreplay attempt fails.


A Zap run will have a _scheduled_ status when Zapier attempts to replay it or schedules it for replay later. The interval between failed replay attempts increases each time after the initial Zap run.
Example
If a Zap initially fails at 1:00 PM:  
| Attempt  | Interval between attempts  | Example  |  
| --- | --- | --- |  
| First  | 5 minutes after initial trigger event  | 1:05 PM  |  
| Second  | 30 minutes after last attempt  | 1:35 PM  |  
| Third  | 1 hour after last attempt  | 2:35 PM  |  
| Fourth  | 3 hours after last attempt  | 5:35 PM  |  
| Fifth  | 6 hours after last attempt  | 11:35 PM  |  
The final replay will occur about 10 hours, 35 minutes after the first error.
### Limitations of replay from Zap history
  * Your Zap must be turned on.
  * [Filter](https://help.zapier.com/hc/en-us/articles/8496276332557) and [Paths](https://help.zapier.com/hc/en-us/articles/8496288555917) steps are never replayed. 
    * Zapier will not replay them even if replaying a previous failed step would change the conditions used in the Filter or Paths steps.
  * You must have enough [tasks](https://help.zapier.com/hc/en-us/articles/8496196837261) left in your account to cover failed steps. 
    * You can [upgrade your plan](https://zapier.com/app/billing/plans) if you need to replay steps before your billing cycle resets.
  * You must replay steps within 60 days of the initial trigger event.
  * Autoreplay will not replay Zap runs with an on hold status. You must [manually replay](https://help.zapier.com/hc/en-us/articles/8496241726989#manually-replay-failed-zap-runs) them in Zap history or in the Zap editor instead. Manually replaying on hold runs requires a [paid plan](https://zapier.com/app/billing/plans).
  * You cannot replay failed Zap runs if you significantly change the Zap afterwards, including: 
    * Deleting one or more steps in your Zap.
    * Delete the entire Zap.
    * Adding one or more steps to the Zap.
    * Moving one or more steps within the Zap.
    * Change the app, trigger, or action used in the Zap to a different app, trigger, or action.
  * You can replay failed Zap runs if you: 
    * Change the app, trigger, or action used in the Zap to a new version of the same app, trigger, or action that's comparable to the previous version you were using.
    * Change fields within the Zap, you can replay failed steps.
  * If you turn off autoreplay, Zapier will disable all scheduled future attempts to replay failed actions even if you turn autoreplay back on before the next attempt.
  * If a step has an on hold status because of an expired app connection, any scheduled replays will not replay the step until you [reconnect your app](https://help.zapier.com/hc/en-us/articles/8496290788109#h_01H90TMQPTCFW2X263FFKVGHR8).
  * In [Teams](https://help.zapier.com/hc/en-us/articles/8496307504909) and [Enterprise](https://help.zapier.com/hc/en-us/articles/8496291989645) accounts, you must be a super admin or owner to enable account-wide autoreplay.


## Replay entire Zap run
If you want to re-run your entire Zap using previous data, starting from the trigger, you can do so from within the [Zap editor](https://help.zapier.com/hc/en-us/articles/16722578092429). Unlike replaying from Zap history, when you replay from the Zap editor, Zapier will:
  * Create a new run that will appear separately in your Zap history. 
    * In the Zap editor, the original run shows a **replay icon** ![actionAutoRenew](https://cdn.zapier.com/storage/photos/6e4e25d2c0b53ab70c19fb91836afe49.png) with the replay count, and you can navigate between the original and its replays from the Zap outline.
  * Replay every step of the Zap starting with the trigger.
  * Replay every step regardless of step [status](https://help.zapier.com/hc/en-us/articles/8496291148685#view-status-of-zap-runs-0-0).
  * Replay [Filter](https://help.zapier.com/hc/en-us/articles/8496276332557) and [Paths](https://help.zapier.com/hc/en-us/articles/8496288555917) steps using the current published Zap workflow.
  * Edit trigger run data from a previous Zap run, then replay the Zap using the modified data.
  * Replay the Zap after deleting, adding, moving steps.
  * Replay the Zap after changing the action app or event used in the Zap.


Learn more about how to [replay an entire Zap run](https://help.zapier.com/hc/en-us/articles/8496241726989#h_01HPFJ7K8PAG1KRXND2G5PEWWD).
Available on plans:
![A grey X](https://cdn.zapier.com/storage/photos/b6b88934aaa06abf874adf600aa39b02.png)
Free
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Professional
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Team
![A green checkmark](https://cdn.zapier.com/storage/photos/f342bf0b5228dcdc5329dd97411473cb.png)
Enterprise
### Limitations of replaying an entire Zap run
  * Your Zap must be turned on.
  * You must have enough [tasks](https://help.zapier.com/hc/en-us/articles/8496196837261) left in your account to cover replayed steps. 
    * You can [upgrade your plan](https://zapier.com/app/billing/plans) if you need to replay steps before your billing cycle resets.
  * When you replay an entire Zap, it's considered a new Zap run. Any successful steps will count towards your [task usage](https://help.zapier.com/hc/en-us/articles/8496196837261), even if they were already counted in a previous run.
  * You must replay steps within 60 days of the initial trigger event.
  * If you change the trigger app or event, you will not be able to replay the Zap.
  * If a step has an expired app connection, Zapier will not replay the step until you [reconnect your app](https://help.zapier.com/hc/en-us/articles/8496290788109#h_01H90TMQPTCFW2X263FFKVGHR8).
  * You can only edit trigger data from previous Zap runs if you [connected the app account to Zapier](https://help.zapier.com/hc/en-us/articles/8496258785421) or if the connection was shared with you.
  * You can select up to 10 Zap runs to replay at the same time.


Learn how to [set up replay](https://help.zapier.com/hc/en-us/articles/8496241726989-Replay-Zap-runs).
​
Was this article helpful?
Yes No
249 out of 264 found this helpful
![](https://help.zapier.com/hc/theming_assets/01KS0H0GMK8KQNY3NEQDKC1JZ8)
###  Zapier Early Access 
Get access to tomorrow’s no-code automation products and features today. By opting-in to our current and future pre-release products, you’ll work directly with the Zapier product team and join a dedicated community of automation enthusiasts.  [ Learn more about Zapier Early Access ](https://zapier.com/early-access)
  * ![](https://help.zapier.com/hc/theming_assets/01JZR2ZRJH6C69M65PSB5NYH30)
###  [ Contact Support ](https://zapier.com/app/get-help%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)
Get help from Zapier Support.  [ Contact Support ](https://zapier.com/app/get-help%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)
  * ![](https://help.zapier.com/hc/theming_assets/01JZR2ZRTMGK9BXSSE2PF68WW0)
###  [ Visit Community ](https://community.zapier.com/%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)
Find answers and inspiration.  [ Visit Community ](https://community.zapier.com/%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)
  * ![](https://help.zapier.com/hc/theming_assets/01JZR2ZS34E2SGZQ24R55QBXJG)
###  [ Hire an Expert ](https://zapier.com/experts%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)
Leverage professionals across the globe ready to help.  [ Hire an Expert ](https://zapier.com/experts%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)
  * ![](https://help.zapier.com/hc/theming_assets/01JZR2ZSE0YZ76GXR7S1Q7XK1T)
###  [ Zapier Learn ](https://learn.zapier.com/%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)
Take courses designed to help you become a better Zapier user.  [ Zapier Learn ](https://learn.zapier.com/%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20)


  * [Pricing](https://zapier.com/pricing)
  * [Help](https://zapier.com/app/get-help)
  * [Developer Platform](https://zapier.com/platform)
  * [Press](https://zapier.com/press)
  * [Jobs](https://zapier.com/jobs/)
  * [Enterprise](https://zapier.com/enterprise)
  * [Templates](https://zapier.com/templates)
  * [App Integrations](https://zapier.com/apps)
  * [Partners Program](https://zapier.com/l/partners)


## Follow us
  * [](http://www.facebook.com/ZapierApp?utm_source=zapier.com&amp;utm_medium=referral&amp;utm_campaign=zapier "Follow us on Facebook")
  * [](http://www.linkedin.com/company/zapier/?utm_source=zapier.com&amp;utm_medium=referral&amp;utm_campaign=zapier "Follow us on LinkedIn")
  * [![X](https://res.cloudinary.com/zapier-media/image/upload/f_auto/q_auto/v1726153486/site-layout/footer/x_kvry9x.svg)](https://x.com/zapier?utm_source=zapier.com&utm_medium=referral&utm_campaign=zapier "Follow us on X")
  * [](http://www.youtube.com/user/ZapierApp/videos?utm_source=zapier.com&amp;utm_medium=referral&amp;utm_campaign=zapier "See helpful Zapier videos on Youtube")
  * [](https://zapier.com/blog/feeds/latest/ "Subscribe to our blog")


Zapier
[ ](https://zapier.com)
© 2026 Zapier Inc. 
  * Manage cookies 
  * [Legal](https://zapier.com/legal)
  * [Privacy](https://zapier.com/privacy)


https://zapier.com/app/get-help 
/hc/theming_assets/01JZR2ZK3D3Y0ADNZ8F0CV4D6K
Contact Support 
Get help from Zapier Support. 
custom
https://community.zapier.com/ 
/hc/theming_assets/01JZR2ZKSCWGDD7D04T9RZX68G
Visit Community 
Find answers and inspiration. 
custom
https://zapier.com/experts 
/hc/theming_assets/01JZR2ZM3MWFKK8WDP5T7GQQK2
Hire an Expert 
Leverage professionals across the globe ready to help. 
custom
https://learn.zapier.com/ 
/hc/theming_assets/01JZR2ZK6BXT3PS08JX85FNJDN
Zapier Learn 
Take courses designed to help you become a better Zapier user. 
custom
https://zapier.com/blog/ 
/hc/theming_assets/01JZR2ZN61HHQ1GWY0XHAF6NAE
Zapier Blog 
Read the Zapier blog for tips on productivity, automation, and growing your business. 
custom
https://go.zapier.com/webinars-on-demand/ 
/hc/theming_assets/01JZR2ZPTH4JAK7CPCP0AD12Q7
Zapier Webinars 
Learn about automation anytime, anywhere with our on-demand webinar library. 
quick start guide, troubleshoot zaps with AI, map fields 
