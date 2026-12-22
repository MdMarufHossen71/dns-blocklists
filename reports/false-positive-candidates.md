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

- Candidates: 3907
- exact popular domain: 2
- subdomain of popular: 3905
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2007 |
| `amazonaws.com` | 821 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 60 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 34 |
| `googleapis.com` | 34 |
| `google.com` | 31 |
| `linkedin.com` | 26 |
| `akamaized.net` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 16 |
| `spotify.com` | 14 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3hyjqptbt9dpx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pacontainer.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dn34cbtcv9mef.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `device-metrics-us-ud.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `d28nwox1gdjlve.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `qualtrics-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro |
| `cac-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `w3-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_pro |
| `bucket-x4mjdy6bvtf5.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `livetech.shopee.ph.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `ads-prod-narrowcasting.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `df7ok8j6on3a4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `app-analytics.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro |
| `bigdata.ssp.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `rum-http-intake.logs.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_pro |
| `dg6gu9iqplusg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ad-interactions-prod-lb-7-457706752.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `insight.business.hsbc.com` | `hsbc.com` | subdomain | hagezi_pro |
| `rtmpott.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d3numuoibysgi8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3vpf6i51y286p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d149mkdvjofx4v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adserving-com-f11-ads-de-976869676.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1ks8roequxbwa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dz5bomaog2c5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2juccxzu13rax.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `euc-word-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro |
| `djm080u34wfc5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads-server-lb-2025-347698553.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `fcmatch.google.com` | `google.com` | subdomain | hagezi_pro |
| `d2e7rsjh22yn3g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2au4l2o128joe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `usdclog-1571272846.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d81mfvml8p5ml.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `flyinad-bucket83908e77-m1zawid3awth.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7865
- exact popular domain: 2
- subdomain of popular: 7863
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2547 |
| `amazonaws.com` | 2051 |
| `googleapis.com` | 571 |
| `xiaomi.com` | 240 |
| `azure.com` | 236 |
| `azurewebsites.net` | 195 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 102 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `mi.com` | 72 |
| `amazon.com` | 71 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `ams20prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `livetech.shopee.ph.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `ads-prod-narrowcasting.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `stats.appsflyer.com.akamaized.net` | `akamaized.net` | subdomain | onehosts_xtra |
| `app-analytics-978814483201.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ad-interactions-prod-lb-799516835.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3fr49y3ejekk5.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `stats-fm.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `8ynyg5w9vfbdb1s.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate |
| `adtech-ams-video-prod-ap-south-1.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `fsdownload.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |
| `analytics.python.org` | `python.org` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `fesfafesa32.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `wp.salesforce.com` | `salesforce.com` | subdomain | onehosts_xtra |
| `web-ivcbrasil-tag.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d27x9po2cfinm5.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `fr.feedback.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d14bvk55lekxdw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1mahxde95gw5l.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `pgteu1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `mqtt-mini.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `mads.amazon.com` | `amazon.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `a301.w62d.akamai.net` | `akamai.net` | subdomain | onehosts_xtra |
| `d1cr9zxt7u0sgu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `h5.tv.mi.com` | `mi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `tracking.ibm.uber.com` | `uber.com` | subdomain | hagezi_ultimate |
| `browser-http-intake.logs.datadoghq.com` | `datadoghq.com` | subdomain | abpvn, adguard_dns_filter, frellwit_swedish, oisd_big, peter_lowe, steven_black, turkish_ad_hosts |
| `dfjlgfb4lxka5.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1vqm5k0hezeau.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `app.market.xiaomi.com` | `xiaomi.com` | subdomain | onehosts_xtra |
| `jisusaiche.global.ssl.fastly.net` | `fastly.net` | subdomain | onehosts_xtra |
| `d17757b88bjr2y.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `hybrid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `7352232859-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ad-interactions-prod-lb-1360779871.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `cloud-images.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dsm06prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |

## family

- Candidates: 6097
- exact popular domain: 6
- subdomain of popular: 6091
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2786 |
| `amazonaws.com` | 1314 |
| `googleapis.com` | 500 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 145 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 72 |
| `fastly.net` | 66 |
| `mi.com` | 59 |
| `akamaized.net` | 45 |
| `google.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `tiktok.com` | 41 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 23 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28nwox1gdjlve.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `5321738462-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `livetech.shopee.ph.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `ads-prod-narrowcasting.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `rum-http-intake.logs.datadoghq.com` | `datadoghq.com` | subdomain | peter_lowe |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adserving-com-f11-ads-de-976869676.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `5213961186-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d30khefupvgmk0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `errortracker-gdfrgubrf6aza6ct.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `hospital-prod-bucket.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus, urlhaus |
| `d3rxqouo2bn71j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `app-analytics-978814483201.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ad-interactions-prod-lb-799516835.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `stats-fm.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d2ry9vue95px0b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3plfjw9uod7ab.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `deguxtdhf6d01.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8ynyg5w9vfbdb1s.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d1gofkrkum4ehe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adtech-ams-video-prod-ap-south-1.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `fsdownload.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `analytics.python.org` | `python.org` | subdomain | hagezi_pro_plus |
| `exitsplash.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dh0uktvqfaomb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2kcdt2f2esbdy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d3l4l87i1ykapf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `web-ivcbrasil-tag.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d27x9po2cfinm5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1miwkthq39xj8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ninja.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `in-mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d221oziut8gs4d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fr.feedback.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d36jcszes5m5y9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `fls-eu.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `rtb.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `d1jh13j6azkbbi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3309
- exact popular domain: 0
- subdomain of popular: 3309
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1990 |
| `amazonaws.com` | 624 |
| `xiaomi.com` | 96 |
| `mi.com` | 51 |
| `azurewebsites.net` | 48 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 22 |
| `akamaized.net` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 16 |
| `google.com` | 16 |
| `fastly.net` | 15 |
| `googleapis.com` | 9 |
| `spotify.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3hyjqptbt9dpx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `pacontainer.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dn34cbtcv9mef.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `device-metrics-us-ud.amazon.com` | `amazon.com` | subdomain | hagezi_normal |
| `d28nwox1gdjlve.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `qualtrics-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_normal |
| `w3-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `livetech.shopee.ph.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `ads-prod-narrowcasting.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `df7ok8j6on3a4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `app-analytics.snapchat.com` | `snapchat.com` | subdomain | hagezi_normal |
| `bigdata.ssp.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `rum-http-intake.logs.datadoghq.com` | `datadoghq.com` | subdomain | hagezi_normal |
| `dg6gu9iqplusg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-interactions-prod-lb-7-457706752.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3numuoibysgi8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3vpf6i51y286p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d149mkdvjofx4v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ks8roequxbwa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dz5bomaog2c5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2juccxzu13rax.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `djm080u34wfc5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-server-lb-2025-347698553.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `fcmatch.google.com` | `google.com` | subdomain | hagezi_normal |
| `d2e7rsjh22yn3g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2au4l2o128joe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `usdclog-1571272846.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d81mfvml8p5ml.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `flyinad-bucket83908e77-m1zawid3awth.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `hospital-prod-bucket.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1n6jx7iu0qib6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3rxqouo2bn71j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad-interactions-prod-lb-1426714899.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `app-analytics-978814483201.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ad-interactions-prod-lb-799516835.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2bkkt3kqfmyo0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `stats-fm.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4629
- exact popular domain: 2
- subdomain of popular: 4627
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2145 |
| `amazonaws.com` | 1067 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 135 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 69 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `akamaized.net` | 44 |
| `tiktok.com` | 41 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 39 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 23 |
| `fastly.net` | 21 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3hyjqptbt9dpx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pacontainer.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dn34cbtcv9mef.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `device-metrics-us-ud.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d28nwox1gdjlve.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `qualtrics-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `cac-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `w3-reporting.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `bucket-x4mjdy6bvtf5.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `livetech.shopee.ph.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `ads-prod-narrowcasting.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `df7ok8j6on3a4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `app-analytics.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro_plus |
| `bigdata.ssp.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `d2wy8f7a9ursnm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dg6gu9iqplusg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `exceptions-na2.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ad-interactions-prod-lb-7-457706752.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `insight.business.hsbc.com` | `hsbc.com` | subdomain | hagezi_pro_plus |
| `rtmpott.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d3numuoibysgi8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2fhjyz3dwdx87.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `clarity-a-sc.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d3vpf6i51y286p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d149mkdvjofx4v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dyj8pbcnat4xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adserving-com-f11-ads-de-976869676.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1ks8roequxbwa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dz5bomaog2c5t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2juccxzu13rax.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `inference-app-gateway.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `euc-word-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `appsgrowthpromo-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `djm080u34wfc5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `errortracker-gdfrgubrf6aza6ct.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `ads-server-lb-2025-347698553.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `fcmatch.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d2au4l2o128joe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1163
- exact popular domain: 0
- subdomain of popular: 1163
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 479 |
| `googleapis.com` | 450 |
| `cloudfront.net` | 186 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `azure.com` | 5 |
| `slack.com` | 5 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `5321738462-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5213961186-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `hospital-prod-bucket.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8ynyg5w9vfbdb1s.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `aicloude-1-400f1slf.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `fsdownload.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `fesfafesa32.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `zzaalewsos6esyvatpsh13i0pr3f87.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5342621972-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242929966-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d11eq81k50lwgi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7352232859-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `h0j99c1ka032mamd84hd.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `9910255032-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6p3zgdti8ushle.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `fsdfdsfdssdsaassa.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `supportrecover.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8992214210-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dkdi62c415jru.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `nnh5ze4bprgvdrmq1i1y.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `g6fej22mfwcumraf.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `8522573785-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `2norn6o7s288t.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `rm01b4c6d3e8d4e2c8d1d2c.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `homologacao-sisp.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7962515780-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `breloadingmrank-58ey9h.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8992909857-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `2-doc.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `fhzot2fl0zjs.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5691854321-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1181706051-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `28fm8cz3umsd.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `5253001601-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9562074563-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `vhon4f6hx2m80jt13qcu.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `66849931.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1lxhc4jvstzrp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dsfhsdhd456hd654ghdgdfgh.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |

## ultimate

- Candidates: 6209
- exact popular domain: 2
- subdomain of popular: 6207
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2355 |
| `amazonaws.com` | 1723 |
| `googleapis.com` | 555 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 174 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `azure.com` | 69 |
| `apple.com` | 68 |
| `mi.com` | 61 |
| `akamaized.net` | 59 |
| `google.com` | 49 |
| `amazon.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 24 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d28nwox1gdjlve.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `5321738462-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `livetech.shopee.ph.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `ads-prod-narrowcasting.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3kpkrgd3aj4o7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `s24-3rd-party-ads-javascript.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `adserving-com-f11-ads-de-976869676.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5213961186-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `errortracker-gdfrgubrf6aza6ct.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `hospital-prod-bucket.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, urlhaus |
| `has.spserv.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d3rxqouo2bn71j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `app-analytics-978814483201.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ad-interactions-prod-lb-799516835.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vivid-staging-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `stats-fm.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d2ry9vue95px0b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3plfjw9uod7ab.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `deguxtdhf6d01.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8ynyg5w9vfbdb1s.s3-website-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1gofkrkum4ehe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adtech-ams-video-prod-ap-south-1.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `aicloude-1-400f1slf.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `fsdownload.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `analytics.python.org` | `python.org` | subdomain | hagezi_ultimate |
| `exitsplash.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dh0uktvqfaomb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `fesfafesa32.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d3l4l87i1ykapf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `web-ivcbrasil-tag.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d27x9po2cfinm5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1miwkthq39xj8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ninja.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `d221oziut8gs4d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `fr.feedback.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `fls-eu.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `rtb.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `d1jh13j6azkbbi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

