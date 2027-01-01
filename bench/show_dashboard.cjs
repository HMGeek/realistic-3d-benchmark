const {chromium}=require('playwright');
(async()=>{
  const ctx=await chromium.launchPersistentContext('/tmp/bench-dash-profile',{
    channel:'chrome', headless:false, viewport:null,
    args:['--kiosk','--app=http://127.0.0.1:8899/index.html','--no-first-run','--no-default-browser-check','--disable-session-crashed-bubble','--disable-features=Translate']
  });
  await new Promise(()=>{});
})();
