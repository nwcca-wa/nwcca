/**
 * Run once from Extensions > Apps Script in the PRIVATE NWCCA response spreadsheet.
 * Creates a new Google Form, not a public spreadsheet. Google Forms adds a response tab.
 */
function setupNWCCAMembershipForm() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  if (!ss) throw new Error('Open the intended response spreadsheet first.');
  const props = PropertiesService.getScriptProperties();
  const existing = props.getProperty('NWCCA_FORM_ID');
  if (existing) {
    const prior = FormApp.openById(existing);
    console.log('Existing form: ' + prior.getPublishedUrl());
    return;
  }
  const form = FormApp.create('NWCCA Membership Application | 西北中华文化联谊会会员申请 | 西北中華文化聯誼會會員申請');
  form.setDescription('Membership requires interest in Chinese culture and payment of annual dues. Submitting this application does not confirm membership or payment. Your information will be used for NWCCA membership administration and kept confidential under Article IX. Contact presidentnwcca@gmail.com with questions.\n会员资格须符合章程并缴纳年度会费。提交申请不代表已缴费或正式入会。资料仅用于会务管理，按章程第九条保密。\n會員資格須符合章程並繳納年度會費。提交申請不代表已繳費或正式入會。資料僅用於會務管理，按章程第九條保密。');
  form.setConfirmationMessage('Application received. NWCCA will contact you about next steps. 申请已收到，协会将联系您。申請已收到，協會將聯絡您。');
  form.setPublishingSummary(false);
  form.setAllowResponseEdits(false);
  form.setLimitOneResponsePerUser(false);
  form.addTextItem().setTitle('Full name | 姓名').setRequired(true);
  form.addTextItem().setTitle('Email | 电子邮箱 | 電子郵箱').setValidation(FormApp.createTextValidation().requireTextIsEmail().build()).setRequired(true);
  form.addTextItem().setTitle('Phone (optional) | 电话（选填）| 電話（選填）');
  form.addTextItem().setTitle('City (optional) | 居住城市（选填）| 居住城市（選填）');
  form.addMultipleChoiceItem().setTitle('Application type | 申请类型 | 申請類型').setChoiceValues(['New membership | 新会员 | 新會員','Renewal | 续会 | 續會']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Preferred language | 首选语言 | 首選語言').setChoiceValues(['简体中文','繁體中文','English']).setRequired(true);
  form.addCheckboxItem().setTitle('Consent | 同意').setChoiceValues(['I agree that NWCCA may use my information to process this application and administer membership under Article IX. | 我同意协会按章程第九条处理申请及管理会员资料。| 我同意協會按章程第九條處理申請及管理會員資料。']).setRequired(true);
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  props.setProperty('NWCCA_FORM_ID', form.getId());
  if (form.supportsAdvancedResponderPermissions()) form.setPublished(true);
  form.setAcceptingResponses(true);
  console.log('RESPONDER URL: ' + form.getPublishedUrl());
  console.log('ADMIN URL: ' + form.getEditUrl());
}
