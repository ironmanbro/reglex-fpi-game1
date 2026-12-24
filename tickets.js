/* Trade Desk tickets. Each entry in T is a rule plus a recipe: names, amounts and dates are drawn fresh
   every time and the answer is worked out from the rule, so a ticket never comes round twice.
   - ref: the case in questions.csv whose quote is shown. law: used where the rule is not in the bank (tax).
   - make(r) returns {t, facts, q, opts, work}. opts[0] is right; the other three are real mistakes, each with its reason.
   Tax texts were read on 23 Dec 2026. Check them again after every Finance Act. Run node tests/check_tickets.js after a change. */
const TICKETS=(()=>{
  /* ---- numbers and dates ---- */
  const L=1e5,CR=1e7;
  const inr=n=>"₹"+Math.round(n).toLocaleString("en-IN"),num=n=>Math.round(n).toLocaleString("en-IN");
  const trim=(x,d)=>String(+x.toFixed(d)),cr=n=>"₹"+(+trim(n/CR,2)).toLocaleString("en-IN")+" crore",pct=(x,d=2)=>trim(x,d)+"%";
  const DAY=864e5,add=(d,n)=>new Date(d.getTime()+n*DAY),wk=d=>d.getUTCDay()%6===0;
  const tdays=(d,n)=>{while(n>0){d=add(d,1);if(!wk(d))n--;}return d;};
  const day=(d,w)=>d.toLocaleDateString("en-GB",Object.assign({day:"numeric",month:"long",year:"numeric",timeZone:"UTC"},w?{weekday:"long"}:{}));
  const utc=(y,m,d)=>new Date(Date.UTC(y,m,d));
  function rng(f){const r={f,int:(a,b,s=1)=>a+s*Math.floor(f()*(Math.floor((b-a)/s)+1)),pick:a=>a[Math.floor(f()*a.length)]};
    r.fund=()=>r.pick(A)+" "+r.pick(B)+" "+r.pick(["Fund","Growth Fund","Opportunities Fund","Equity Fund","Partners Fund"]);
    r.co=()=>r.pick(X)+" "+r.pick(Y);
    r.two=g=>{const a=g();let b=g();while(b.split(" ")[0]===a.split(" ")[0])b=g();return [a,b];};
    r.weekday=(a,b)=>{let d=add(a,r.int(0,Math.round((b-a)/DAY)));while(wk(d))d=add(d,1);return d;};return r;}
  /* invented names */
  const A=["Quillmere","Osprey","Larkspur","Thornbury","Halcyon","Wexmoor","Saltmarsh","Juniper","Ravenna","Fernhollow","Tidewell","Marigold","Copperline","Bluegum","Snowdrift","Sandpiper","Amberley","Driftwood","Hazelmere","Nightjar"],B=["Point","Harbour","Ridge","Vale","Crest","Reach","Hollow","Bay","Grove","Field"];
  const X=["Sarayu","Neelpari","Tamra","Vetiver","Indusvale","Chinar","Malhar","Kaverin","Palash","Suvarna Rekha","Champak","Devdar","Aravalli Fold","Konkan Tide","Mogra","Shisham"],Y=["Motors","Cement","Foods","Logistics","Textiles","Power Tools","Paper Mills","Ceramics","Cables","Tea Works","Shipping","Glass"];

  /* ---- tax texts that are not in the bank ---- */
  const FII="The Act says Foreign Institutional Investor. FPIs registered with SEBI count as one (Notification S.O. 199(E), 22 January 2014, which NSE's investor page lists as still in force).";
  const ACT="Income-tax Act, 2025 (in force 1 April 2026), ",TAX_NOTE="Before surcharge and cess.";
  const LAW={
    s210:t=>[ACT+"section 210(1), Table",t],
    stcg:"3. Short-term capital gains referred to in section 196 arising from the transfer of such securities. 20%",
    stother:"2. Short-term capital gains (not being short-term capital gains referred to in section 196) arising from the transfer of such securities. 30%",
    ltother:"4. Long-term capital gains (not being long-term capital gains referred to in section 198 arising from the transfer of such securities). 12.5%",
    ltcg:"5. Long-term capital gains referred to in section 198 arising from the transfer of such securities which exceeds ₹ 125000. 12.5 %",
    hold:[ACT+"section 2(101)","“short-term capital asset” means a capital asset held by an assessee for not more than twenty-four months immediately preceding the date of its transfer; and (b) where the capital asset is a–– (i) security listed in a recognised stock exchange in India […] the provisions of sub-clause (a) shall have effect, as if for the words “twenty-four months”, the words “twelve months” had been substituted"],
    setoff:[ACT+"section 108(2)","(a) any short-term capital asset is a loss, such loss shall be set off against the income, computed in respect of any other capital asset for that year; (b) any long-term capital asset is a loss, such loss shall be set off against the income computed in respect of any other long-term capital asset for that year."],
    tds:[ACT+"section 393(2), Table Sl. No. 15 and Note 2","tax shall be deducted at the rate of— (a) 20%; or (b) where an agreement referred to in section 159(1) or 159(2) applies to the payee and if the payee has furnished a certificate referred to in section 159(8), as the case may be, then, income-tax shall be deducted at the rate or rates of income-tax provided in such agreement for such income, if such rate is lower than 20%."],
    notds:[ACT+"section 393(4), Table Sl. No. 16 (cases where no tax is deducted)","Income, by way of capital gains arising from the transfer of securities referred to in section 210, if payable to a Foreign Institutional Investor."],
    gsec:["Taxation and Other Laws (Amendment) Act, 2026 (No. 21 of 2026), section 4, adding Sl. No. 13D to Schedule IV of the Income-tax Act, 2025 from 1 April 2026","13D. Any interest on Government security, and any capital gains arising from the sale, exchange or transfer of such Government security. A Foreign Institutional Investor. Such exemption shall be subject to furnishing of information in such form and manner, as may be prescribed."],
    sttd:["NSE circular NSE/FATAX/73524, 31 March 2026, items 1 and 2","1. Purchase of an equity share in a company […] the contract for the purchase of such share or unit is settled by the actual delivery or transfer of such share or unit. 0.1 per cent. Purchaser. 2. Sale of an equity share in a company […] the contract for the sale of such share or unit is settled by the actual delivery or transfer of such share or unit. 0.1 per cent. Seller."],
    sttf:["NSE circular NSE/FATAX/73524, 31 March 2026 (Finance Act, 2026 rates from 1 April 2026)","(a) Sale of an option in securities has been revised to 0.15% (upto March 31, 2026 – 0.10%); […] (c) Sale of a futures in securities has been revised to 0.05% (upto March 31, 2026 – 0.02%)."],
    stamp:["Indian Stamp Act, 1899, Schedule I, as set out on NSE's stamp duty page","Transfer of Security other than debenture on delivery basis 0.015% Buyer. […] Transfer of Government Securities 0% NA"]
  };
  const own=f=>["Owner",f+", an FPI set up as a company"],noTreaty=["Treaty","No claim made"];

  const T=[
  /* ============ trades and limits ============ */
  {id:"room10",g:"limit",ref:"MON/LIM/108",make(r){const [a,b]=r.two(r.fund),co=r.co(),N=r.int(4,30)*CR,p=r.int(31,62)/10,q=r.int(8,33)/10,h1=Math.round(N*p/100),h2=Math.round(N*q/100),lim=N/10,x=lim-h1-h2;
    return {t:"How much more can we buy?",facts:[["Company",`${co}, ${num(N)} shares, fully diluted`],[a,num(h1)+" shares"],[b,num(h2)+" shares, same investor group"],["Order","Buy as many as the rules allow"]],q:"What is the most the group can buy?",
      opts:[[num(x-1)+" shares"],[num(x)+" shares","That takes the group to exactly 10%. The rule says below 10%."],[num(lim-h1-1)+" shares","That leaves out the sister fund. The whole group counts together."],[num(lim-1)+" shares","That is the ceiling for the whole holding. The group already holds part of it."]],
      work:[`10% of ${num(N)} is ${num(lim)}, and the group must stay below it: at most ${num(lim-1)}.`,`The group holds ${num(h1)} + ${num(h2)} = ${num(h1+h2)}.`,`${num(lim-1)} − ${num(h1+h2)} = ${num(x-1)}.`]};}},
  {id:"after",g:"limit",ref:"MON/LIM/108",make(r){const [a,b]=r.two(r.fund),co=r.co(),over=r.f()<.5,p=r.int(40,62),q=r.int(15,28),c=over?100-p-q+r.int(1,9):100-p-q-r.int(2,9),s=(p+q+c)/10,x=v=>pct(v/10,1);
    const ok=`Allowed. The group will hold ${pct(s,1)}`,bad=`Breach. The group will hold ${pct(s,1)} and must sell the excess within 5 trading days of settlement`;
    return {t:"Clear this order?",facts:[["Company",co+", listed"],[a,"Holds "+x(p)],[b,`Holds ${x(q)}. The same parent owns both funds`],["Order",`${b} buys another ${x(c)}`]],q:"Where does this trade leave the group?",
      opts:over?[[bad],[`Allowed. ${b} will hold only ${x(q+c)}`,"Funds in one investor group are added together."],[`Breach. The group will hold ${pct(s,1)} and has 30 days to sell`,"The time allowed is 5 trading days from settlement."],["Allowed, if the parent tells SEBI first","The rule has no such route. The limit applies whatever is disclosed."]]
        :[[ok],[`Breach. The group will hold ${pct(s,1)}, above a 5% limit`,"The limit for an investor group is below 10%."],[`Breach. Two funds of one parent can't hold the same share`,"They can. Their holdings are added together."],[`Allowed, but only because each fund is counted alone`,"They are counted together. The trade passes because the total is below 10%."]],
      work:[`${x(p)} + ${x(q)} + ${x(c)} = ${pct(s,1)}.`,over?"That is not below 10%, so the excess has to go.":"That is below 10%, so nothing has to be sold."]};}},
  {id:"selldown",g:"limit",ref:"MON/LIM/108",make(r){const [a,b]=r.two(r.fund),co=r.co(),N=r.int(5,40)*CR,lim=N/10,h=Math.round(N*r.int(1003,1090)/1e4),buy=h-lim+r.int(2,9)*L,ex=h-lim+1;
    return {t:"How much has to go?",facts:[["Company",`${co}, ${num(N)} shares, fully diluted`],["Group holding",`${a} and ${b}: ${num(h)} shares together`],["Bought today",num(buy)+" shares"],["Plan","Sell the fewest shares that fix the breach"]],q:"How many shares must the group sell?",
      opts:[[num(ex)],[num(ex-1),"That leaves the group on exactly 10%. It has to be below 10%."],[num(buy),"Only the excess has to go, not everything bought today."],[num(h),"The whole holding becomes FDI only if the excess is not sold in time."]],
      work:[`10% of ${num(N)} is ${num(lim)}. The most the group can keep is ${num(lim-1)}.`,`${num(h)} − ${num(lim-1)} = ${num(ex)}.`]};}},
  {id:"fivedays",g:"date",ref:"MON/LIM/108",make(r){const f=r.fund(),t=r.weekday(utc(2027,0,4),utc(2027,10,20)),s=tdays(t,1);
    return {t:"The clock on a breach",facts:[["Who",f+" and its group"],["Breach",`Bought past 10% of ${r.co()} on ${day(t,1)}`],["Settled",day(s,1)],["Assume","No exchange holidays"]],q:"What is the last day to sell the excess?",
      opts:[[day(tdays(s,5),1)],[day(tdays(t,5),1),"The clock starts on settlement, not on the trade date."],[day(add(s,5),1),"These are trading days. Weekends don't count."],[day(add(s,30),1),"Thirty days is not the time allowed here."]],
      work:["Start from settlement, "+day(s,1)+".","Count 5 trading days and skip the weekend: "+day(tdays(s,5),1)+"."]};}},
  {id:"aiflimit",g:"limit",ref:r=>r?"AIF/LIM/021":"AIF/LIM/022",make(r,k){const c12=k===0,cap=c12?25:10,F=r.int(16,120)*5*CR,now=Math.round(F*r.int(2,cap-4)/100),m=F*cap/100-now,o=F*(c12?10:25)/100-now;
    return {t:"Room for one more round",facts:[["Fund",`${r.fund()}, a Category ${c12?r.pick(["I","II"]):"III"} AIF. Not a large value fund`],["Investable funds",cr(F)],["Already in",`${cr(now)} in ${r.co()}, unlisted`],["Request","Put more into the same company"]],q:"What is the most it can add?",
      opts:[[cr(m)],[o>0?cr(o):"Nothing",`${c12?"10% is the limit for Category III.":"25% is the limit for Categories I and II."}`],[cr(F*cap/100),"That ignores what the fund already has in the company."],[cr(F*cap/100+now),"The earlier investment uses up the limit. It doesn't add to it."]],
      work:[`${cap}% of ${cr(F)} is ${cr(F*cap/100)}.`,`Less ${cr(now)} already invested: ${cr(m)}.`]};},kinds:2},
  {id:"cat3",g:"limit",ref:"MON/INV/117",make(r){const f=r.fund(),C=r.int(6,40)*10*CR,h=C*r.int(4,20)/100,m=C/4-h;
    return {t:"An FPI in an Indian hedge fund",facts:[["Investor",f+", an FPI"],["Fund",`Category III AIF, corpus ${cr(C)}`],["Holds now",cr(h)],["Assume","The corpus stays the same size"]],q:"How much more can the FPI take over from other investors?",
      opts:[[cr(m)],[C/10-h>0?cr(C/10-h):"Nothing","10% is the limit for listed shares. For a Category III AIF it is 25%."],[cr(C/4),"That ignores what the FPI already holds."],[cr(C/2-h),"The limit is a 25% stake, not half the fund."]],
      work:[`25% of ${cr(C)} is ${cr(C/4)}.`,`Less ${cr(h)} already held: ${cr(m)}.`]};}},
  {id:"mfborrow",g:"limit",ref:"MFU/BOR/021",make(r){const N=r.int(12,90)*50*CR,b=N*r.int(2,9)/100,m=N/5-b;
    return {t:"Cash for redemptions",facts:[["Scheme",r.fund().split(" ").slice(0,2).join(" ")+" "+r.pick(["Midcap","Flexi Cap","Value","Short Duration","Balanced"])+", a mutual fund scheme"],["Net assets",cr(N)],["Already borrowed",cr(b)],["Need","Temporary cash to pay redemptions"]],q:"How much more can the scheme borrow?",
      opts:[[cr(m)],[cr(N/5),"The loan it already has counts towards the 20%."],[cr(N/10-b),"The limit is 20% of net assets, not 10%."],[cr(N/4-b),"The limit is 20% of net assets, not 25%."]],
      work:[`20% of ${cr(N)} is ${cr(N/5)}.`,`Less ${cr(b)} already borrowed: ${cr(m)}.`]};}},
  {id:"unsettled",g:"limit",ref:"INV/SET/404",make(r){const f=r.fund(),co=r.co(),h=r.int(20,90)*1000,b=r.int(5,18)*1000;
    return {t:"Sell it before it settles?",facts:[["Fund",f+", an FPI"],["Settled holding",`${num(h)} shares of ${co}`],["Bought today",num(b)+" more, settling tomorrow"],["Stock lending","Not used"]],q:"How many shares can it sell today?",
      opts:[[num(h)],[num(h+b),"An FPI can't sell against a purchase that hasn't settled."],[num(b),"These are the ones it can't sell yet."],["None until tomorrow","The settled shares are free to sell."]],
      work:["Only settled shares can be sold.",`Settled: ${num(h)}. Today's ${num(b)} must wait.`]};}},
  {id:"anchor",g:"limit",ref:"IPO/ANC/021",make(r){const p=r.int(24,180)*5,lot=100,need=Math.ceil(10*CR/p/lot)*lot,o=[need+r.int(0,4)*lot,need-r.int(1,4)*lot,Math.floor(5*CR/p/lot)*lot,Math.floor(2*CR/p/lot)*lot];
    return {t:"Who gets in as an anchor?",facts:[["Issue",r.co()+", main board, book built"],["Anchor price",inr(p)+" a share"],["Applications","Four funds have applied"],["Desk","Only one is big enough"]],q:"Which application meets the minimum size?",
      opts:o.map((n,i)=>[num(n)+" shares",i?`Worth ${cr(n*p)}. The minimum is ₹10 crore.`:undefined]),
      work:[`At ${inr(p)} a share, ₹10 crore needs ${num(Math.ceil(10*CR/p))} shares.`,`${num(o[0])} shares are worth ${inr(o[0]*p)}.`]};}},
  {id:"retail",g:"limit",ref:"IPO/BID/003",make(r){const lot=r.pick([12,18,25,30,36,45]),p=Math.round(r.int(12500,14900)/lot),v=lot*p,n=Math.floor(2*L/v);
    return {t:"Still a retail bid?",facts:[["Issue",r.co()+", main board"],["Lot size",lot+" shares"],["Bid price",inr(p)+" a share"],["Investor","An individual who wants to stay in the retail group"]],q:"What is the most lots this investor can bid for?",
      opts:[[n+" lots"],[n+1+" lots",`That is ${inr((n+1)*v)}, over ₹2 lakh.`],[n-1+" lots",`That fits, but one more lot still stays within ₹2 lakh.`],[Math.floor(5*L/v)+" lots","The retail limit is ₹2 lakh, not ₹5 lakh."]],
      work:[`One lot costs ${lot} × ${inr(p)} = ${inr(v)}.`,`${n} lots cost ${inr(n*v)}. ${n+1} would cost ${inr((n+1)*v)}.`]};}},

  /* ============ money and dates ============ */
  {id:"netshort",g:"settle",ref:"SET/NET/703",make(r){const s=r.int(20,80),p=s+r.int(8,45),b=r.int(5,18),c=r.int(2,b-1),v=n=>cr(n*CR);
    return {t:"Fund the settlement",facts:[["Fund",r.fund()+". Uses net settlement of funds"],["Bought only",v(p)+" of shares it did not sell"],["Sold only",v(s)+" of shares it did not buy"],["Bought and sold",`${r.co()}: bought ${v(b)}, sold ${v(c)}`]],q:"How much money must it bring for its purchases?",
      opts:[[v(p-s+b)],[v(p-s),"The purchase of the share it also sold has to be funded too."],[v(p+b),"Bought-only and sold-only trades can be netted against each other."],[v(p+b-s-c),"A share that is both bought and sold stays out of the netting."]],
      work:[`Net the one-way trades: ${v(p)} − ${v(s)} = ${v(p-s)}.`,`Add the purchase that can't be netted: ${v(b)}.`,`${v(p-s)} + ${v(b)} = ${v(p-s+b)}.`]};}},
  {id:"netlong",g:"settle",ref:"SET/NET/702",make(r){const p=r.int(15,60),x=r.int(4,20),s=p+x,b=x+r.int(3,15),v=n=>cr(n*CR);
    return {t:"Sold more than it bought",facts:[["Fund",r.fund()+". Uses net settlement of funds"],["Sold only",v(s)],["Bought only",v(p)],["Bought and sold",`${r.co()}: bought ${v(b)}, sold less than it bought`]],q:"How much money must it bring for its purchases?",
      opts:[[v(b)],["Nothing","The spare sale money can't pay for the share that was both bought and sold."],[v(b-x),"The spare sale money can't be used against that purchase."],[v(p+b),"The bought-only trades are covered by the sold-only trades."]],
      work:[`One-way trades: sales of ${v(s)} cover purchases of ${v(p)}.`,`The extra ${v(x)} can't be used for the share that went both ways.`,`So the fund brings ${v(b)}.`]};}},
  {id:"latefee",g:"settle",ref:"FEE/LAT/176",make(r){const one=r.f()<.5,d=r.int(3,28),fee=one?4500:500,ot=one?500:4500;
    return {t:"The fee came in late",facts:[["Fund",r.fund()],["Category",one?"Category I FPI":"Category II FPI"],["Paid",d+" days late"],["When","After 3 January 2027"]],q:"How much late fee is due?",
      opts:[[inr(d*fee)],[inr(d*ot),`That is the daily rate for Category ${one?"II":"I"}.`],[inr(fee),"The late fee runs for every day."],[inr(one?230000:23000),"That is the registration fee itself."]],
      work:[`Category ${one?"I":"II"} pays ${inr(fee)} a day.`,`${d} × ${inr(fee)} = ${inr(d*fee)}.`]};}},
  {id:"odifee",g:"settle",ref:"FEE/ODI/174",make(r){const n=r.int(4,38);
    return {t:"Collect the ODI fee",facts:[["Issuer",r.fund()+", a Category I FPI"],["ODI subscribers",String(n)],["Period","One three-year block"],["When","After 3 January 2027"]],q:"How much regulatory fee must it deposit?",
      opts:[[inr(n*75000)],[inr(75000),"The fee is due for every subscriber."],[inr(n*75000*3),"It is due once every three years, not every year."],[inr(n*25000),"It is ₹75,000 for each subscriber, not split by year."]],
      work:[`${n} subscribers × ₹75,000 = ${inr(n*75000)}.`]};}},
  {id:"fcgpr",g:"date",ref:"FDI/REP/012",make(r){const m=r.weekday(utc(2027,0,4),utc(2027,8,20)),i=add(m,r.int(8,50));
    return {t:"Report the new shares",facts:[["Company",r.co()+", unlisted"],["Money arrived",day(m)],["Shares issued",day(i)],["Investor","A foreign company, under the FDI route"]],q:"What is the last day to file Form FC-GPR?",
      opts:[[day(add(i,30))],[day(add(m,30)),"The clock starts when the shares are issued, not when the money arrives."],[day(add(i,60)),"Sixty days is for Form FC-TRS."],[day(add(m,60)),"That is the last day to issue the shares."]],
      work:[`Shares issued on ${day(i)}.`,`Add 30 days: ${day(add(i,30))}.`]};}},
  {id:"issue60",g:"date",ref:"FDI/PAY/011",make(r){const m=r.weekday(utc(2027,0,4),utc(2027,8,20));
    return {t:"Money in, shares to come",facts:[["Company",r.co()+", unlisted"],["Money arrived",day(m)],["Investor","A foreign company, under the FDI route"],["Status","No shares issued yet"]],q:"By when must the shares be issued?",
      opts:[[day(add(m,60))],[day(add(m,30)),"Thirty days is the time to report an issue in Form FC-GPR."],[day(add(m,90)),"The time allowed is 60 days, not 90."],[day(add(m,180)),"The time allowed is 60 days, not 180."]],
      work:[`Count 60 days from ${day(m)}: ${day(add(m,60))}.`,"After that, the money has to go back."]};}},
  {id:"fctrs",g:"date",ref:"FDI/REP/014",make(r){const a=r.weekday(utc(2027,0,4),utc(2027,8,20)),gap=r.int(6,25),paid=r.f()<.5,b=add(a,gap);
    return {t:"Which date counts?",facts:[["Deal",`A resident sells ${r.co()} shares to a foreign buyer`],["Money received",day(paid?a:b)],["Shares transferred",day(paid?b:a)],["Form","FC-TRS"]],q:"What is the last day to file?",
      opts:[[day(add(a,60))],[day(add(b,60)),`The earlier date counts, and that is ${paid?"the money":"the transfer"}.`],[day(add(a,30)),"Thirty days is for Form FC-GPR."],[day(add(b,30)),"The time allowed is 60 days, and it runs from the earlier date."]],
      work:[`The earlier date is ${day(a)}, ${paid?"when the money arrived":"when the shares moved"}.`,`Add 60 days: ${day(add(a,60))}.`]};}},

  /* ============ tax ============ */
  {id:"stcg",g:"tax",cite:"Income-tax Act, 2025, sections 196 and 210",law:[LAW.s210(LAW.stcg),LAW.hold],make(r){const f=r.fund(),c=r.int(8,60)*10*L,g=r.int(8,60)*2*L,m=r.int(2,10);
    return {t:"A quick profit",facts:[own(f),["Shares",`${r.co()}, listed. Held ${m} months`],["Cost and sale",`Bought for ${inr(c)}, sold on the exchange for ${inr(c+g)}`],noTreaty],q:"How much income-tax is due on the gain?",
      opts:[[inr(g*.2)],[inr(g*.125),"12.5% is for long-term gains. A listed share turns long-term after 12 months."],[inr(g*.3),"30% is for short-term gains outside section 196. This sale was on the exchange and paid STT."],[inr((c+g)*.2),"Tax is on the gain, not on the sale value."]],
      work:[`Gain: ${inr(c+g)} − ${inr(c)} = ${inr(g)}.`,`Held for 12 months or less, sold on the exchange: 20%.`,`20% of ${inr(g)} is ${inr(g*.2)}.`],note:TAX_NOTE};}},
  {id:"ltcg",g:"tax",cite:"Income-tax Act, 2025, sections 198 and 210",law:[LAW.s210(LAW.ltcg),LAW.hold],make(r){const f=r.fund(),c=r.int(8,60)*10*L,g=r.int(5,60)*2*L+1.25*L,m=r.int(14,40);
    return {t:"A patient profit",facts:[own(f),["Shares",`${r.co()}, listed. Held ${m} months. STT paid both times`],["Cost and sale",`Bought for ${inr(c)}, sold for ${inr(c+g)}`],["Other gains","None this year"]],q:"How much income-tax is due on the gain?",
      opts:[[inr((g-1.25*L)*.125)],[inr(g*.125),"The first ₹1,25,000 of these gains is not taxed."],[inr(g*.2),"20% is for short-term gains. These shares were held for more than 12 months."],[inr((g-1.25*L)*.2),"The exemption is right, but the long-term rate is 12.5%."]],
      work:[`Gain: ${inr(g)}.`,`Less ₹1,25,000: ${inr(g-1.25*L)}.`,`12.5% of that is ${inr((g-1.25*L)*.125)}.`],note:TAX_NOTE+" No treaty claim."};}},
  {id:"holding",g:"tax",cite:"Income-tax Act, 2025, sections 2(101) and 210",law:[LAW.hold,LAW.s210(LAW.stcg),LAW.s210(LAW.ltcg)],make(r){const f=r.fund(),b=r.weekday(utc(2025,4,5),utc(2026,1,20)),yr=new Date(Date.UTC(b.getUTCFullYear()+1,b.getUTCMonth(),b.getUTCDate())),lg=r.f()<.5;let s=add(yr,(lg?1:-1)*r.int(4,20));while(wk(s))s=add(s,lg?1:-1);
    const S="Short-term, taxed at 20%",G="Long-term, taxed at 12.5% above ₹1,25,000";
    return {t:"Short or long?",facts:[own(f),["Shares",r.co()+", listed, STT paid"],["Bought",day(b)],["Sold",day(s)]],q:"How is the gain taxed?",
      opts:lg?[[G],[S,"It was held for more than 12 months."],["Short-term, because it was held for less than 24 months","24 months is for assets that are not listed. A listed share needs only 12."],["Long-term, taxed at 20%","The holding period is right, but the long-term rate is 12.5%."]]
        :[[S],[G,"It was held for less than 12 months."],["Short-term, taxed at 30%","30% is for short-term gains outside section 196. This sale paid STT."],["Long-term, taxed at 20%","It was held for less than 12 months, so it is short-term."]],
      work:[`Twelve months ended on ${day(yr)}.`,`The sale came ${lg?"after":"before"} that, so the gain is ${lg?"long":"short"}-term.`],note:TAX_NOTE};}},
  {id:"dividend",g:"tax",cite:"Income-tax Act, 2025, section 393(2)",law:[LAW.tds,LAW.s210("1. Income in respect of securities other than units referred to in section 208. (a) 20% in case of Foreign Institutional Investor")],make(r){const f=r.fund(),d=r.int(5,80)*2*L,k=r.pick(["low","none","high"]),t=k==="high"?25:r.pick([5,15]),rate=k==="low"?t:20;
    const opts=[[inr(d*rate/100)]];
    if(k==="low")opts.push([inr(d*.2),"The treaty rate is lower and the certificate is on file, so the treaty rate applies."],[inr(d*.125),"12.5% is for long-term gains, not dividends."],[inr(d*(20+t)/100),"The treaty rate replaces the 20%. It isn't added to it."]);
    else opts.push([inr(d*t/100),k==="none"?"Without the residency certificate, the lower treaty rate can't be used here.":"The treaty rate counts only when it is lower than 20%."],[inr(d*.125),"12.5% is for long-term gains, not dividends."],["Nothing","Only the FPI's gains on sale are free of deduction. Dividends are not."]);
    return {t:"The dividend is paid today",facts:[own(f),["Dividend",`${inr(d)} from ${r.co()}`],["Treaty rate",t+"% on this dividend"],["Tax residency certificate",k==="none"?"Not received":"On file"]],q:"How much tax is deducted from the dividend?",opts,
      work:[k==="low"?`The treaty rate, ${t}%, is below 20% and the certificate is on file.`:k==="none"?"No certificate, so the 20% rate applies.":`The treaty rate, ${t}%, is not lower than 20%, so 20% applies.`,`${rate}% of ${inr(d)} is ${inr(d*rate/100)}.`],note:TAX_NOTE};}},
  {id:"coupons",g:"tax",cite:"Income-tax Act, 2025, Schedule IV and section 210",law:[LAW.gsec,LAW.s210("1. Income in respect of securities other than units referred to in section 208. (a) 20% in case of Foreign Institutional Investor")],make(r){const f=r.fund(),a=r.int(5,60)*2*L;let b=r.int(5,60)*2*L;if(a===b)b+=2*L;
    return {t:"Two coupons, one tax bill",facts:[own(f),["Government bond",`${inr(a)} interest. Exemption details filed`],["Company bond",`${inr(b)} interest from ${r.co()}`],["Year","April 2026 to March 2027"]],q:"How much income-tax is due on the interest?",
      opts:[[inr(b*.2)],[inr((a+b)*.2),"Since 1 April 2026, an FPI's interest on government securities is exempt."],[inr(a*.2),"It is the other way round. The government bond is the exempt one."],["Nothing","The exemption covers government securities only."]],
      work:["Interest on the government bond: exempt.",`Interest on the company bond: 20% of ${inr(b)} is ${inr(b*.2)}.`],note:TAX_NOTE+" No treaty claim."};}},
  {id:"gsecgain",g:"tax",cite:"Income-tax Act, 2025, Schedule IV and section 210",law:[LAW.gsec,LAW.s210(LAW.stcg)],make(r){const f=r.fund(),a=r.int(5,60)*2*L;let b=r.int(5,60)*2*L;if(a===b)b+=2*L;const m=r.int(2,10);
    return {t:"Bonds and shares, same day",facts:[own(f),["Government bond",`${inr(a)} gain. Exemption details filed`],["Shares",`${inr(b)} gain on ${r.co()}, sold on the exchange`],["Held",m+" months, both"]],q:"How much income-tax is due?",
      opts:[[inr(b*.2)],[inr((a+b)*.2),"The gain on the government bond is exempt for an FPI since 1 April 2026."],[inr(a*.3+b*.2),"30% would be for other short-term gains. The government bond is exempt."],[inr(b*.125),"12.5% is for long-term gains. These shares were held for less than 12 months."]],
      work:["Gain on the government bond: exempt.",`Short-term gain on shares: 20% of ${inr(b)} is ${inr(b*.2)}.`],note:TAX_NOTE+" No treaty claim."};}},
  {id:"bondgain",g:"tax",cite:"Income-tax Act, 2025, section 210",law:k=>[LAW.s210(k?LAW.ltother:LAW.stother),LAW.hold],kinds:2,make(r,k){const f=r.fund(),g=r.int(5,50)*4*L,m=k?r.int(14,36):r.int(2,10);
    return {t:"Selling a company bond",facts:[own(f),["Bond",`Listed debenture of ${r.co()}`],["Held",m+" months"],["Gain",inr(g)+". No STT on this sale"]],q:"How much income-tax is due on the gain?",
      opts:k?[[inr(g*.125)],[inr((g-1.25*L)*.125),"The ₹1,25,000 exemption is for shares and equity funds that paid STT."],[inr(g*.2),"20% is for short-term gains on shares sold with STT."],[inr(g*.3),"30% is for short-term gains. This bond was held for more than 12 months."]]
        :[[inr(g*.3)],[inr(g*.2),"20% is for shares and equity funds sold with STT. A bond is neither."],[inr(g*.125),"12.5% is for long-term gains. This bond was held for less than 12 months."],["Nothing","The exemption covers government securities, not company bonds."]],
      work:[`A listed bond held ${m} months is ${k?"long":"short"}-term.`,`${k?"12.5":"30"}% of ${inr(g)} is ${inr(g*(k?.125:.3))}.`],note:TAX_NOTE+" No treaty claim."};}},
  {id:"notds",g:"tax",cite:"Income-tax Act, 2025, section 393(4)",law:[LAW.notds],make(r){const f=r.fund(),c=r.int(10,60)*10*L,g=r.int(5,50)*2*L,k=r.f()<.5;
    return {t:"Paying out a sale",facts:[own(f),["Sale",`${r.co()} shares sold on the exchange for ${inr(c+g)}`],["Gain",`${inr(g)}, ${k?"short":"long"}-term`],["Payout","Due to the FPI today"]],q:"How much tax must be deducted from the payout?",
      opts:[["Nothing"],[inr(g*(k?.2:.125)),"The gain is taxable, but it isn't deducted from the payout. The FPI pays the tax itself."],[inr((c+g)*.2),"20% is deducted from dividends and interest, not from sale money."],[inr((c+g)*.001),"That is the size of the STT, which is a separate tax."]],
      work:["No tax is deducted at source on an FPI's gains from selling securities.","The FPI still owes tax on the gain and pays it directly."]};}},
  {id:"loss",g:"tax",cite:"Income-tax Act, 2025, section 108(2)",law:[LAW.setoff,LAW.s210(LAW.stcg)],kinds:2,make(r,k){const f=r.fund(),g=r.int(20,60)*2*L,l=r.int(4,18)*2*L,net=k?g-l:g;
    return {t:"Can the loss help?",facts:[own(f),["Gain",`${inr(g)}, short-term, listed shares with STT`],["Loss",`${inr(l)}, ${k?"short":"long"}-term, listed shares with STT`],["Year","Both in the same tax year"]],q:"How much income-tax is due this year?",
      opts:k?[[inr(net*.2)],[inr(g*.2),"A short-term loss can be set off against any gain of the year."],[inr(net*.125),"The gain left over is short-term, so the rate is 20%."],[inr((g+l)*.2),"The loss is taken off the gain, not added to it."]]
        :[[inr(net*.2)],[inr((g-l)*.2),"A long-term loss can only be set off against long-term gains."],[inr((g-l)*.125),"The loss can't be used here, and the gain is short-term."],[inr(g*.125),"12.5% is for long-term gains. This gain is short-term."]],
      work:k?[`A short-term loss can reduce this gain: ${inr(g)} − ${inr(l)} = ${inr(net)}.`,`20% of ${inr(net)} is ${inr(net*.2)}.`]:["A long-term loss can't reduce a short-term gain.",`20% of ${inr(g)} is ${inr(g*.2)}. The loss can be carried forward.`],note:TAX_NOTE+" No treaty claim."};}},
  {id:"sttcash",g:"tax",cite:"Finance (No. 2) Act, 2004, Chapter VII (STT rates)",law:[LAW.sttd],make(r){const f=r.fund(),b=r.int(5,60)*5*L;let s=r.int(5,60)*5*L;if(s===b)s+=5*L;
    return {t:"STT on the day's trades",facts:[["Fund",f],["Bought",`${inr(b)} of ${r.co()}`],["Sold",`${inr(s)} of ${r.co()}`],["Settled","By delivery, on the exchange"]],q:"How much securities transaction tax does the fund pay?",
      opts:[[inr((b+s)*.001)],[inr(s*.001),"On delivery trades, the buyer pays STT as well."],[inr(b*.001),"On delivery trades, the seller pays STT as well."],[inr((b+s)*.00025),"0.025% is for sales that are not settled by delivery."]],
      work:[`Buying: 0.1% of ${inr(b)} is ${inr(b*.001)}.`,`Selling: 0.1% of ${inr(s)} is ${inr(s*.001)}.`,`Together ${inr((b+s)*.001)}.`]};}},
  {id:"sttfo",g:"tax",cite:"Finance (No. 2) Act, 2004, Chapter VII, as amended by the Finance Act, 2026",law:[LAW.sttf],make(r){const f=r.fund(),u=r.int(4,60)*10*L,o=r.int(2,30)*2*L;
    return {t:"STT on futures and options",facts:[["Fund",f],["Futures sold",inr(u)],["Options sold",inr(o)+" of premium"],["Trade date",day(r.weekday(utc(2026,3,6),utc(2027,2,12)))]],q:"How much securities transaction tax does the fund pay?",
      opts:[[inr(u*.0005+o*.0015)],[inr(u*.0002+o*.001),"Those are the rates that ended on 31 March 2026."],[inr((u+o)*.0005),"0.05% is for futures. Options are charged 0.15% of the premium."],[inr((u+o)*.0015),"0.15% is for options. Futures are charged 0.05%."]],
      work:[`Futures: 0.05% of ${inr(u)} is ${inr(u*.0005)}.`,`Options: 0.15% of ${inr(o)} is ${inr(o*.0015)}.`,`Together ${inr(u*.0005+o*.0015)}.`]};}},
  {id:"stampduty",g:"tax",cite:"Indian Stamp Act, 1899, Schedule I",law:[LAW.stamp],make(r){const f=r.fund(),b=r.int(5,60)*4*L,s=r.int(5,60)*4*L,g=r.int(5,40)*4*L;
    return {t:"Stamp duty on three trades",facts:[["Fund",f],["Shares bought",inr(b)+", delivered"],["Shares sold",inr(s)+", delivered"],["Government bonds bought",inr(g)]],q:"How much stamp duty does the fund pay?",
      opts:[[inr(b*.00015)],[inr((b+s)*.00015),"Only the buyer pays. The sale costs this fund nothing."],[inr((b+g)*.00015),"The rate on government securities is 0%."],[inr(b*.00003),"0.003% is for trades that are not settled by delivery."]],
      work:[`Shares bought: 0.015% of ${inr(b)} is ${inr(b*.00015)}.`,"Shares sold: the buyer on the other side pays.","Government bonds: 0%."]};}}
  ];

  /* one ticket: the options must all be different, or the numbers are drawn again */
  function build(id,f){
    const t=T.find(x=>x.id===id),r=rng(f||Math.random);
    for(let i=0;i<60;i++){
      const k=t.kinds?r.int(0,t.kinds-1):0,m=t.make(r,k),s=m.opts.map(o=>o[0]);
      if(new Set(s).size===4&&!s.some(x=>/NaN|undefined|Infinity|₹-|^-|₹0($| )/.test(x)))
        return Object.assign({id,g:t.g,ref:typeof t.ref==="function"?t.ref(k===0):t.ref,law:typeof t.law==="function"?t.law(k):t.law,cite:t.cite,fii:t.g==="tax"&&/section 210|Schedule IV|section 393/.test(t.cite||"")?FII:""},m);
    }
    throw new Error("No clean ticket for "+id);
  }
  const DESKS={all:["Mixed desk",()=>true],trade:["Trades and limits",t=>t.g==="limit"],money:["Money and dates",t=>t.g==="settle"||t.g==="date"],tax:["Tax",t=>t.g==="tax"]};
  return {build,DESKS,ids:d=>T.filter(DESKS[d][1]).map(t=>t.id),_:{T,LAW}};
})();
if(typeof module!=="undefined")module.exports=TICKETS;
