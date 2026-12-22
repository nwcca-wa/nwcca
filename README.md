# NWCCA 西北中华文化联谊会网站（初版）

本项目采用纯 HTML、CSS、JavaScript，不需要 npm、服务器或编译。简体中文、繁体中文和英文可切换。英文协会名称、服务区域、标志和宣传语为建议稿；示例活动不代表真实安排。

## 1. GitHub Pages 部署（网页操作）

1. 登录 GitHub。建议为协会创建 GitHub Organization（如可用名称 `nwcca`），至少两名可信管理员，开启双因素认证。也可以先用你的个人账号建立仓库 `nwcca-website`。
2. New repository → Public → Create repository。若创建协会独立站点，可用 `<organization>.github.io` 作仓库名。
3. 解压 ZIP，把 `index.html`、`style.css`、`app.js`、`content.js`、`assets/`、`.nojekyll` 和 `README.md` 上传至仓库根目录，而不是再套一层文件夹。网页上传时注意隐藏文件 `.nojekyll`；它对这个纯静态项目是可选的。
4. Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main → / (root) → Save。
5. 到 Pages 设置页面查看发布地址与状态。项目网站通常为 `https://你的用户名.github.io/nwcca-website/`；组织站点通常为 `https://组织名.github.io/`。
6. 如需独立域名，在购买并验证域名后按 GitHub 官方说明配置 DNS、Custom domain 和 Enforce HTTPS。不要使用未经确认的域名。

官方文档：https://docs.github.com/en/pages/quickstart

## 2. 日常更新

编辑 `content.js` 并提交（Commit changes），发布系统会重新部署。所有数组中的三种语言顺序是简体、繁体、英文。不要把会员名单、报名记录、API 密钥、银行卡信息等放到公开仓库中。

- `settings`: 联系邮箱、地址、二维码、入会/志愿者/留言表单、捐款/缴费链接、合作方案、章程和财务公开文件。
- `events`: 每条包括 id、demo（是否示例）、status（upcoming / past）、category（festival / community / sports / education）、theme（red / green / gold）、date、title、poster、desc、url、image。真实活动确认后设置 demo:false；删除示例活动；活动结束后手动改成 past。
- `news`: 新闻标题、说明、日期、demo 和可选 url。
- `board`: 例如 `{name:['姓名','姓名','Name'], role:['职务','職務','Role'], bio:['简介','簡介','Bio']}`。
- `sponsors`: 例如 `{name:['名称','名稱','Name'],desc:['简介','簡介','Description'],logo:'assets/sponsor.png',url:'https://example.org'}`。
- `galleries`: 例如 `{image:'assets/event.jpg',alt:['活动照片','活動照片','Event photo']}`。
- `resources`: 本地公共服务链接；上线前逐个核实。
- 图片、公开 PDF 放在 `assets/` 中，使用相对路径。照片发布前取得授权，尤其是儿童照片。

真实活动示例格式（以下为格式示范，不是实际公告）：

```js
{id:'event-001',demo:false,status:'upcoming',category:'festival',theme:'red',date:'YYYY-MM-DD',title:['活动名称','活動名稱','Event name'],poster:['海报标题','海報標題','Poster title'],desc:['时间地点及介绍','時間地點及介紹','Time, venue and description'],url:'https://你的正式报名链接',image:'assets/event.jpg'}
```

## 3. 会务服务接入

GitHub Pages 只托管公开静态内容，不提供数据库、后台登录、收款、票务发放或扫码核验。GitHub Pages 不适合主要用于商业交易的网站。协会官网以文化展示与公共信息为主，交易在第三方平台完成；如未来交易或会员后台成为主要功能，应迁移至适合的托管服务。

- Google Forms（https://forms.google.com/）：创建入会、志愿者、联系表单；确认外部公众可以填写，关闭公开响应摘要；响应表格仅授权工作人员。将发布后的填表链接写入 settings。不要用编辑链接。
- Eventbrite（https://www.eventbrite.com/organizer/）：创建实际活动、设置免费或收费票、数量和日期，测试邮件电子票与 Organizer 扫码签到。将已发布的活动链接放入 events[].url。
- Stripe Payment Links（https://stripe.com/payments/payment-links）：协会授权人员开设并验证协会账户后，创建捐款/会费链接，写入 settings。可用 PayPal 或其他经核验服务替代。第三方可能收费。请勿将私钥写进网页。捐款税务资格未确认之前不要宣传可抵税。
- 会员专属信息需要身份认证和访问控制。不能通过隐藏网页或前端密码实现安全会员区。
- 上线前补充正式隐私政策、退款政策、捐款说明、联系人及准确协会身份；只收集必要个人数据。

## 4. 本地预览

直接打开 index.html 或在此目录运行 `python3 -m http.server 8000` 后访问 http://localhost:8000 。通过七个导航入口切换栏目。首页轮播可手动切换，活动页可分类筛选。空链接按钮会显示待开放，不会假装支付或报名成功。

## 5. 上线检查

- 正式中英文名称、服务区域、标志、理事名单和联系方式均经协会确认。
- 删除所有示例活动/新闻，替换为真实信息；补充资源、正式政策及文件。
- 用实际用户测试第三方表单、付款、票务、扫码及权限，确认费用和退款流程。
- 在 iPhone / Android / 微信内置浏览器测试，尤其是外部支付页面；提供备用联系方式。
- 仓库建议使用协会组织账号、至少两位管理员、两步验证和审批流程。
