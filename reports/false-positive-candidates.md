# False-positive review candidates

This report lists blocked domains that overlap with a curated list of
popular legitimate services. It is a **prioritisation aid for human
review**, not proof that a block is wrong and never an automatic
allowlist. Some entries may be intentionally blocked, and many real
false positives involve services that are not in the popular-domain
seed list at all.

If a candidate is a genuine false positive, report it with the domain,
the affected output and a short reproduction. Add a reviewed override
to `config/allowlist.txt` or a source-scoped exception in
`config/source-exceptions.yaml`.

## balanced

- Candidates: 3993
- exact popular domain: 2
- subdomain of popular: 3991
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2022 |
| `amazonaws.com` | 898 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 60 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `apple.com` | 36 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 29 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `akamaized.net` | 20 |
| `azure.com` | 16 |
| `fastly.net` | 16 |
| `spotify.com` | 15 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d35kbxc0t24sp8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d28zyuve5ft9dj.cloudfront.net` | `cloudfront.net` | subdomain | phishing_filter |
| `d3mt4q5p9blrvc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2w7avhumdk0s6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ana-collector-alb-eu-iron-1607188281.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `pgteu5-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `ph2-cc-pages.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `sherlock-events-sampler.ebay.com` | `ebay.com` | subdomain | hagezi_pro |
| `metrics.o.webex.com` | `webex.com` | subdomain | hagezi_pro |
| `app-analytics-978814483201.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dc8xl0ndzn2cb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2tc1zttji8e3a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `rum27.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `dbn3wu0k6poiv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `aws-practical-frontend.s3.dualstack.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d29dbajta0the9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dybxezbel1g44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads-mspremium-io-1878973238.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `tracker-load-balancer-matomo-1106885468.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `annonseweb.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ads-277240063.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1jwpd11ofhd5g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d34ko97cxuv4p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qgd3yzs41yp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `apiproxy-log-nlb-d0872ab45f5e09a4.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `l4-metrics-agent-s1-56401ca284db905a.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3nz96k4xfpkvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d33otidwg56k90.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dn6rwwtxa647p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3beefy8kd1pr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `webops-gtm.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_pro |
| `d3j9574la231rm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3og8t183i1vbg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `k8s-umami-umaminex-06896a3d77-1894516666.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `sandbox.xmpush.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2g9nmtuil60cb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d194zjmj02lpmi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `trap.skype.com` | `skype.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7987
- exact popular domain: 2
- subdomain of popular: 7985
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2570 |
| `amazonaws.com` | 2130 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 236 |
| `azurewebsites.net` | 196 |
| `microsoft.com` | 177 |
| `windows.com` | 120 |
| `apple.com` | 101 |
| `live.com` | 99 |
| `akamaized.net` | 83 |
| `google.com` | 75 |
| `amazon.com` | 73 |
| `mi.com` | 72 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `tiktok.com` | 52 |
| `facebook.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `performance-partners.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `account-track-fr-pubgw-umxvynd-2129058884.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6652869514-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `aws-logs-978814483201-eu-central-1.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dxzdq7un7c7hs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7393710830-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dn6rwwtxa647p.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, turkish_ad_hosts |
| `d3beefy8kd1pr7.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `boostbox-banner.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | abpvn, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `graph.instagram.com` | `instagram.com` | subdomain | anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `pcappstore.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, onehosts_xtra, shadowwhisperer_malware |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `gallery.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `vn-adtech-prod-infrastructure.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `logs-insights.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6112591191-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `iot-in-logser.realme.com` | `realme.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `ep7.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `prd-tracking-service-ingress-502252124.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dataplane.rum.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `itag.ads.linkedin.com` | `linkedin.com` | subdomain | abpvn |
| `d351izjhjvccs2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `5214005440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `p4-cywqe4triosp4-m6usgshememtc34m-if-v6exp3-v4.metric.gstatic.com` | `gstatic.com` | subdomain | phishing_filter |
| `d16saj1xvba76n.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `c3771637.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dp45nhyltt487.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ads.snapchat.com` | `snapchat.com` | subdomain | abpvn, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black, turkish_ad_hosts |
| `ads.spotify.com` | `spotify.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `lms.roblox.com` | `roblox.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ad-manager-apps-alb-1621110004.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `matomo-lb-1084211074.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6912535722-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1yt8zt4633tzi.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, hagezi_ultimate, oisd_big, onehosts_xtra, youslist |
| `d2nin2iqst0txp.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1mj578wat5n4o.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |

## family

- Candidates: 6215
- exact popular domain: 6
- subdomain of popular: 6209
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2807 |
| `amazonaws.com` | 1391 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 146 |
| `microsoft.com` | 121 |
| `live.com` | 90 |
| `azure.com` | 71 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `tiktok.com` | 44 |
| `amazon.com` | 43 |
| `apple.com` | 40 |
| `google.com` | 40 |
| `akamaized.net` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 35 |
| `hubspot.com` | 29 |
| `reddit.com` | 26 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28zyuve5ft9dj.cloudfront.net` | `cloudfront.net` | subdomain | phishing_army, phishing_filter |
| `dt4f1zrb25v4h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2w7avhumdk0s6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2tc1zttji8e3a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `6652869514-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d36jhebyn1q1vn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `pornhubhelp.zendesk.com` | `zendesk.com` | subdomain | hagezi_nsfw |
| `vry1c9qmofnkp1uraf7d.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `broadstreet-common.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `7393710830-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `prod.appnexus.map.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `dn6rwwtxa647p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3beefy8kd1pr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ilove-asians.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `8522399666-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d17r09u85jydn7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `trap.skype.com` | `skype.com` | subdomain | hagezi_pro_plus |
| `graph.instagram.com` | `instagram.com` | subdomain | hagezi_pro_plus |
| `mobilecrashreporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pcappstore.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `d25racy3pduw1s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3o9njeb29ydop.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1nk4exgclz1oi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `gallery.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-infrastructure.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `6112591191-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d30hmmv7rkqf5w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `ll-prod-itm-matomo-alb-698616260.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1oykxszdrgjgl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3bsbtr7gp443k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iot-in-logser.realme.com` | `realme.com` | subdomain | hagezi_pro_plus |
| `d3bbyfw7v2aifi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dataplane.rum.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d11bdev7tcn7wh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `nm-mb-collector-lb-2118323421.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3427
- exact popular domain: 0
- subdomain of popular: 3427
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1998 |
| `amazonaws.com` | 658 |
| `xiaomi.com` | 157 |
| `mi.com` | 54 |
| `azurewebsites.net` | 49 |
| `microsoft.com` | 48 |
| `samsung.com` | 40 |
| `tiktok.com` | 35 |
| `apple.com` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 18 |
| `akamaized.net` | 16 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `azure.com` | 15 |
| `spotify.com` | 10 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d35kbxc0t24sp8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3mt4q5p9blrvc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2w7avhumdk0s6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ana-collector-alb-eu-iron-1607188281.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `smetrics.mastercard.com` | `mastercard.com` | subdomain | hagezi_normal |
| `sherlock-events-sampler.ebay.com` | `ebay.com` | subdomain | hagezi_normal |
| `metrics.o.webex.com` | `webex.com` | subdomain | hagezi_normal |
| `app-analytics-978814483201.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dc8xl0ndzn2cb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2tc1zttji8e3a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dbn3wu0k6poiv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d29dbajta0the9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dybxezbel1g44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-mspremium-io-1878973238.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `tracker-load-balancer-matomo-1106885468.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `annonseweb.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads-277240063.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1jwpd11ofhd5g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d34ko97cxuv4p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qgd3yzs41yp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `apiproxy-log-nlb-d0872ab45f5e09a4.elb.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `l4-metrics-agent-s1-56401ca284db905a.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3nz96k4xfpkvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d33otidwg56k90.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dn6rwwtxa647p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3beefy8kd1pr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `webops-gtm.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_normal |
| `d3j9574la231rm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3og8t183i1vbg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `k8s-umami-umaminex-06896a3d77-1894516666.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | hagezi_normal |
| `sandbox.xmpush.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d2g9nmtuil60cb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d194zjmj02lpmi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `trap.skype.com` | `skype.com` | subdomain | hagezi_normal |
| `adx.tv.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2zrhnhjlfcuhf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4747
- exact popular domain: 2
- subdomain of popular: 4745
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2167 |
| `amazonaws.com` | 1142 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 120 |
| `live.com` | 90 |
| `azure.com` | 68 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `tiktok.com` | 44 |
| `amazon.com` | 42 |
| `akamaized.net` | 38 |
| `apple.com` | 38 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 35 |
| `hubspot.com` | 29 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d35kbxc0t24sp8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d28zyuve5ft9dj.cloudfront.net` | `cloudfront.net` | subdomain | phishing_filter |
| `d2w7avhumdk0s6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `app-analytics-978814483201.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2tc1zttji8e3a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dybxezbel1g44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tracker-load-balancer-matomo-1106885468.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `annonseweb.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d34ko97cxuv4p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3qgd3yzs41yp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `broadstreet-common.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3nz96k4xfpkvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod.appnexus.map.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `dn6rwwtxa647p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3beefy8kd1pr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3og8t183i1vbg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d194zjmj02lpmi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `trap.skype.com` | `skype.com` | subdomain | hagezi_pro_plus |
| `adx.tv.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `graph.instagram.com` | `instagram.com` | subdomain | hagezi_pro_plus |
| `mobilecrashreporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2zrhnhjlfcuhf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pcappstore.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `pgteu5-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `fbs.smoot.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d2taktuuo4oqx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `uz-analysis.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3o9njeb29ydop.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gallery.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `xdd3colr3edt46ul.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `vn-adtech-prod-infrastructure.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d29lduyskr59p4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `k8s-default-tracking-12d92acef5-947069874.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2dpiwfhf3tz0r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1248
- exact popular domain: 0
- subdomain of popular: 1248
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 554 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 200 |
| `azurewebsites.net` | 16 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28zyuve5ft9dj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `6652869514-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dxzdq7un7c7hs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `vry1c9qmofnkp1uraf7d.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7393710830-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8522399666-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `pcappstore.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6112591191-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5214005440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `p4-cywqe4triosp4-m6usgshememtc34m-if-v6exp3-v4.metric.gstatic.com` | `gstatic.com` | subdomain | phishing_filter |
| `c3771637.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `ec2-18-209-168-198.compute-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8131137229-biura.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6912535722-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8992548939-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `hv8wepb0osdhqel0znc3.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `cybermicto768jubileejhsye6yt6543.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `amzn-s-aphrbdjdn.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5020094113-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `momvcm.s3-website.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7393710830-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `3ni58y31u7dbod.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `bundleadmin.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `d2lwxqei0cv44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `book4timepublic.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `vtuz9en6rlqa.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `amazonwebmailhosting.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6381671012-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `punchnextgen.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `es1oop5eirm15.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `1132837296-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `htdebps3mj75li59.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8491517833-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `vhon4f6hx2m80jt13qcu.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `h4jfqeuvx9i3vez.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8971860005-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9452275065-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3so1q8pr29y0t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, ublock_badware |
| `6423109500-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6316
- exact popular domain: 2
- subdomain of popular: 6314
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2378 |
| `amazonaws.com` | 1789 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 172 |
| `microsoft.com` | 95 |
| `live.com` | 93 |
| `azure.com` | 69 |
| `apple.com` | 67 |
| `mi.com` | 61 |
| `akamaized.net` | 53 |
| `amazon.com` | 50 |
| `google.com` | 48 |
| `linkedin.com` | 48 |
| `tiktok.com` | 47 |
| `samsung.com` | 37 |
| `hubspot.com` | 31 |
| `reddit.com` | 26 |
| `fastly.net` | 25 |
| `epicgames.com` | 24 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28zyuve5ft9dj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `d2w7avhumdk0s6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `performance-partners.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d2tc1zttji8e3a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `account-track-fr-pubgw-umxvynd-2129058884.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6652869514-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `aws-logs-978814483201-eu-central-1.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dxzdq7un7c7hs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `vry1c9qmofnkp1uraf7d.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `broadstreet-common.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `7393710830-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `prod.appnexus.map.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate |
| `dn6rwwtxa647p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3beefy8kd1pr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pagead-tpc.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `8522399666-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `trap.skype.com` | `skype.com` | subdomain | hagezi_ultimate |
| `graph.instagram.com` | `instagram.com` | subdomain | hagezi_ultimate |
| `mobilecrashreporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pcappstore.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_ultimate |
| `d1kfcch39h5g0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3o9njeb29ydop.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `gallery.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `vn-adtech-prod-infrastructure.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `logs-insights.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6112591191-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ll-prod-itm-matomo-alb-698616260.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1oykxszdrgjgl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3bsbtr7gp443k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `iot-in-logser.realme.com` | `realme.com` | subdomain | hagezi_ultimate |
| `live-tracking-service-marketingfabrik.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `ep7.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `d3bbyfw7v2aifi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `prd-tracking-service-ingress-502252124.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dataplane.rum.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d11bdev7tcn7wh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `nm-mb-collector-lb-2118323421.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

