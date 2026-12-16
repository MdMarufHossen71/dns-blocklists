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

- Candidates: 3784
- exact popular domain: 2
- subdomain of popular: 3782
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 714 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `googleapis.com` | 35 |
| `amazon.com` | 34 |
| `google.com` | 29 |
| `linkedin.com` | 25 |
| `akamaized.net` | 24 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `datadoghq.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1g8forfjnu2jh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3oxtn1x3b8d7i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads.cloud.huawei.com` | `huawei.com` | subdomain | hagezi_pro |
| `d2udkjdo48yngu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `do0digwedphcm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `param0untplus.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `eu-ic3.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `vehlo-analytics-708071331.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ams-pageview-public.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `logs.appsource.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d4bt5tknhzghh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1u4z2la3g1n0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dh0c1bz67fuho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `telemetry-prod-1054754349.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `fls-cn.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3q33rbmdkxzj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `profitor-log-collector-75554669.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `matomo-ec2-alb-1031801331.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1kzm6rtbvkdln.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2vig74li2resi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `searchads.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `sentry-external-alb-1519094430.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `analyticsengine.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d20je219bs8hnq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1rgi5lmynkcm4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `da327va27j0hh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `syncplusconfig.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3m9ng807i447x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-elb-new-1772434354.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `daffdlmbsatjn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d28g9g3vb08y70.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `admob.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `pixel-lb-1846267185.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7625
- exact popular domain: 2
- subdomain of popular: 7623
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2528 |
| `amazonaws.com` | 1862 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 232 |
| `azurewebsites.net` | 187 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `amazon.com` | 71 |
| `mi.com` | 71 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vehlo-analytics-708071331.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `z-p15-instagram.c10r.facebook.com` | `facebook.com` | subdomain | onehosts_xtra |
| `trkcmb.business.us.hsbc.com` | `hsbc.com` | subdomain | adguard_dns_filter, adrules_china |
| `analyticsengine.s3.amazonaws.com` | `amazonaws.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, awavenue, hagezi_ultimate, oisd_big, steven_black, turkish_ad_hosts |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `uikit-usage-tracking-gegdbnhvdsb6geh5.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | adrules_china, hagezi_ultimate, oisd_big |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `businessmedia.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china |
| `d2zs3ok949uz2h.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `syd-rum-events-689602952.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `yqchpwxvbg.execute-api.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `ceratizit-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `adserver-clarium-1405844056.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |
| `di-collector-alb-1810496193.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `ads-live-lbs-1947742752.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `dtq9oy2ckjhxu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dk57sacpbi4by.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `clgs-prod-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | onehosts_xtra |
| `d28xpw6kh69p7p.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ism-adserver.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `phan-js.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `d2lzu2a5ishr7o.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `seal.globalsign.com` | `globalsign.com` | subdomain | abpvn, adrules_china, anti_ad_china, turkish_ad_hosts |
| `download-stats.mozilla.org` | `mozilla.org` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ei.monday.com` | `monday.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `v20.vortex-win.data.microsoft.com` | `microsoft.com` | subdomain | adrules_china, anti_ad_china, onehosts_xtra |
| `l4-metrics-agent-s2-6d5a12b23a2c8e62.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `spynet2.microsoft.com` | `microsoft.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d204slsrhoah2f.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `copilot-telemetry.githubusercontent.com` | `githubusercontent.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `events.bitwarden.com` | `bitwarden.com` | subdomain | hagezi_ultimate |
| `d2ers4gi7coxau.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `l2cenfdp7flu0nwy17tg.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d29dbajta0the9.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `track.box.com` | `box.com` | subdomain | hagezi_ultimate |
| `adfair-analytics-alb-648754391.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d9r4lqt28t1fm.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dco-jads-727222375.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |

## family

- Candidates: 5863
- exact popular domain: 6
- subdomain of popular: 5857
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2728 |
| `amazonaws.com` | 1191 |
| `googleapis.com` | 498 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 139 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 18 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `eu-ic3.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `vehlo-analytics-708071331.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `gtm-tagging-vw-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `elq.redhat.com` | `redhat.com` | subdomain | hagezi_pro_plus |
| `searchads.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `analyticsengine.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d8djeoqdr1o19.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `uikit-usage-tracking-gegdbnhvdsb6geh5.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `7412045659-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `otel-loadbalancer-2ae5f70cf7d6c67d.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d28g9g3vb08y70.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `9492080468-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1yovp5idfnhnu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `tz.sec.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `ceratizit-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d1gzvbbs25lcxo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `di-collector-alb-1810496193.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d1get58iwmjrxx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adtech-ams-video-prod-ap-south-1.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dtq9oy2ckjhxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `overwatch.ingest.gdp.blizzard.com` | `blizzard.com` | subdomain | hagezi_pro_plus |
| `d7gse3go4026a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dk57sacpbi4by.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2p3vqj5z5rdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1wsidr7aabb18.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `email-verlification-notice-129233-7c0b1e80.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d28xpw6kh69p7p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ism-adserver.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ad-2057985904.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2lzu2a5ishr7o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `track-eu1.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `download-stats.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `ei.monday.com` | `monday.com` | subdomain | hagezi_pro_plus |
| `l4-metrics-agent-s2-6d5a12b23a2c8e62.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3207
- exact popular domain: 0
- subdomain of popular: 3207
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 584 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 48 |
| `mi.com` | 46 |
| `samsung.com` | 40 |
| `tiktok.com` | 36 |
| `microsoft.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 15 |
| `fastly.net` | 14 |
| `google.com` | 14 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `substack.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1g8forfjnu2jh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3oxtn1x3b8d7i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads.cloud.huawei.com` | `huawei.com` | subdomain | hagezi_normal |
| `d2udkjdo48yngu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `do0digwedphcm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vehlo-analytics-708071331.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ams-pageview-public.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `logs.appsource.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `d4bt5tknhzghh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1u4z2la3g1n0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dh0c1bz67fuho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `telemetry-prod-1054754349.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3q33rbmdkxzj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `profitor-log-collector-75554669.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `matomo-ec2-alb-1031801331.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1kzm6rtbvkdln.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2vig74li2resi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `analyticsengine.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d20je219bs8hnq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1rgi5lmynkcm4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `da327va27j0hh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `syncplusconfig.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3m9ng807i447x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-elb-new-1772434354.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `daffdlmbsatjn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d28g9g3vb08y70.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `appliances-applog.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3lw2k94jnkvbs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dualstack.analytics-alb-269776019.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `prod-pod5-dvc-telemetry-podlbalb-1565820981.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3codndcrka2un.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tz.sec.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d2fuc4clr7gvcn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4426
- exact popular domain: 2
- subdomain of popular: 4424
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2114 |
| `amazonaws.com` | 946 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 130 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 44 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 24 |
| `fastly.net` | 20 |
| `hubspot.com` | 18 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1g8forfjnu2jh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3oxtn1x3b8d7i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ec2-54-177-49-112.us-west-1.compute.amazonaws.com` | `amazonaws.com` | subdomain | dandelion_antimalware |
| `adsmarketingfrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `ads.cloud.huawei.com` | `huawei.com` | subdomain | hagezi_pro_plus |
| `d2udkjdo48yngu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `do0digwedphcm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `param0untplus.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `eu-ic3.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `vehlo-analytics-708071331.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ams-pageview-public.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `logs.appsource.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d4bt5tknhzghh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1u4z2la3g1n0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gtm-tagging-vw-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `dh0c1bz67fuho.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `telemetry-prod-1054754349.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `fls-cn.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3q33rbmdkxzj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `elq.redhat.com` | `redhat.com` | subdomain | hagezi_pro_plus |
| `profitor-log-collector-75554669.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `matomo-ec2-alb-1031801331.eu-north-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1kzm6rtbvkdln.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2vig74li2resi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `searchads.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `sentry-external-alb-1519094430.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analyticsengine.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adsense.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d20je219bs8hnq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1rgi5lmynkcm4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `conversions-config.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `uikit-usage-tracking-gegdbnhvdsb6geh5.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1078
- exact popular domain: 0
- subdomain of popular: 1078
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 449 |
| `amazonaws.com` | 401 |
| `cloudfront.net` | 182 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `7412045659-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9492080468-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `email-verlification-notice-129233-7c0b1e80.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `email-verlification-notice-129227-f4681364.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `xbasugigqiuegiwqdbsx.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, ublock_badware |
| `l2cenfdp7flu0nwy17tg.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `newupdate574573674.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8ynyg5w9vfbdb1s.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `abode-dashboard-media.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6772270547-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `0pd8lppj1gfoba4.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5372585531-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1132837296-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `x4rtvzxy15pnxdcyajoh.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7922199315-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8732950194-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7372235246-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5691854321-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8621597056-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8911600128-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6762338887-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9291014499-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862956835-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `uniproject.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `wasnj0vki.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8842201358-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `vav5zt1csp9hzgg.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `verification-810114-c8de270e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8862512280-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5342204748-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862768766-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6861693947-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bark-android-media.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `elcore-api.azurewebsites.net` | `azurewebsites.net` | subdomain | stalkerware |
| `d2f4zpg1mgzwov.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `pixzku9mls6ixqe6-brh.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d38pfkljtggc9v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dzr4v2ld8fze2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |

## ultimate

- Candidates: 5937
- exact popular domain: 2
- subdomain of popular: 5935
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2323 |
| `amazonaws.com` | 1520 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 165 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `amazon.com` | 48 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `fastly.net` | 25 |
| `reddit.com` | 25 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vehlo-analytics-708071331.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `gtm-tagging-vw-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `elq.redhat.com` | `redhat.com` | subdomain | hagezi_ultimate |
| `linkplay-logs-europe.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `searchads.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `analyticsengine.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3plnp2f9sfye5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `uikit-usage-tracking-gegdbnhvdsb6geh5.germanywestcentral-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `7412045659-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `otel-loadbalancer-2ae5f70cf7d6c67d.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d28g9g3vb08y70.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `9492080468-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `syd-rum-events-689602952.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tz.sec.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `ceratizit-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `di-collector-alb-1810496193.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dtibxkenzotu1k-xw3rs.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1get58iwmjrxx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adtech-ams-video-prod-ap-south-1.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dtq9oy2ckjhxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `overwatch.ingest.gdp.blizzard.com` | `blizzard.com` | subdomain | hagezi_ultimate |
| `d7gse3go4026a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dk57sacpbi4by.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2p3vqj5z5rdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `email-verlification-notice-129233-7c0b1e80.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d28xpw6kh69p7p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ism-adserver.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2azal32wgllwk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ad-2057985904.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2lzu2a5ishr7o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `track-eu1.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate |
| `download-stats.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `ei.monday.com` | `monday.com` | subdomain | hagezi_ultimate |
| `l4-metrics-agent-s2-6d5a12b23a2c8e62.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `chromecontentsuggestions-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `spynet2.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |

