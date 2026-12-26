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

- Candidates: 3983
- exact popular domain: 2
- subdomain of popular: 3981
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2016 |
| `amazonaws.com` | 888 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 31 |
| `linkedin.com` | 25 |
| `akamaized.net` | 22 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 17 |
| `spotify.com` | 14 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3pel2vlstnlu9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d27623md02evp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d8dcj5iif1uz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3t16rotvvsanj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2tm7b3g7gf7d5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `errorordufhwe.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `adservergatewayprod.southcentralus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2kadvyeq051an.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1zw85ny9dtn37.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prod-new-analytics-asg-lb-1114140953.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `server-108-138-199-83.mxp64.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2r7zxxp94uuq9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d204slsrhoah2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3f1m03rbb66gy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_pro |
| `otel-collector-live-pub-1182353078.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `kong07.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2uu46itxfd65q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-coolmobility.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `ddxwjtou7avz0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `newkste01a8f.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `rum26.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `d19f0dp1dh77jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `resources-real1df2382bbundle.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `rddiagnostics-g-jp-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `campaign-tapad.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `voyadoanalytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `tr-shadow.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro |
| `d3aicbrzoy14kh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d16saj1xvba76n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dcjg1gv1px1h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `realtime-signalr.roblox.com` | `roblox.com` | subdomain | hagezi_pro |
| `d2dsya5bkwoi1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2jp87c2eoduan.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7911
- exact popular domain: 2
- subdomain of popular: 7909
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2545 |
| `amazonaws.com` | 2088 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 236 |
| `azurewebsites.net` | 194 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 102 |
| `live.com` | 99 |
| `akamaized.net` | 83 |
| `google.com` | 76 |
| `amazon.com` | 73 |
| `mi.com` | 72 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `tiktok.com` | 50 |
| `facebook.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `digg.analytics.live.com` | `live.com` | subdomain | steven_black |
| `errorordufhwe.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, ublock_badware |
| `adservergatewayprod.southcentralus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `logging.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `html5adkit.plusmo.s3.amazonaws.com` | `amazonaws.com` | subdomain | anti_ad_china, oisd_big |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_ultimate |
| `smartadserver.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `geoplaces.apple.com` | `apple.com` | subdomain | onehosts_xtra |
| `campaign-tapad.s3.amazonaws.com` | `amazonaws.com` | subdomain | anti_ad_china, hagezi_ultimate, oisd_big |
| `tr-shadow.snapchat.com` | `snapchat.com` | subdomain | hagezi_ultimate |
| `collect-prd-alb-539115803.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dcjg1gv1px1h.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `as-ms-pro-loadbala-sugvjp2xlhjz-1716713284.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `gstat.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `landingfrance.americanexpress.com` | `americanexpress.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate |
| `mparticle.map.fastly.net` | `fastly.net` | subdomain | onehosts_xtra, steven_black |
| `d13k7prax1yi04.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra, turkish_ad_hosts |
| `edition-collector-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dufai4b1ap33z.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ads-api.twitter.com` | `twitter.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, awavenue, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black, turkish_ad_hosts |
| `email.internalcomms.doordash.com` | `doordash.com` | subdomain | onehosts_xtra |
| `amplitude.zendesk.com` | `zendesk.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1qrypy5hib3wm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `dmeq7blex6x1u.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `sgaas-vpc-garry-public-alb-1682699535.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `d1ismqgtp337lz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1s5n6wuwgnxf4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `file.market.xiaomi.com` | `xiaomi.com` | subdomain | onehosts_xtra |
| `d1198dzygjftam.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `6912325284-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `rddiagnostics-g-kr-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d26p9ecwyy9zqv.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `us-prod-outer-event-collect-alb-313523844.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `waws-prod-blu-247-e7b3.eastus.cloudapp.azure.com` | `azure.com` | subdomain | onehosts_xtra, stalkerware |
| `d18ql5xgy7gz3p.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d3fxn7cse5tdjr.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `stokson.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `iseller-app-logs.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

## family

- Candidates: 6191
- exact popular domain: 6
- subdomain of popular: 6185
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2790 |
| `amazonaws.com` | 1383 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 143 |
| `microsoft.com` | 121 |
| `live.com` | 90 |
| `azure.com` | 72 |
| `fastly.net` | 67 |
| `mi.com` | 59 |
| `amazon.com` | 43 |
| `google.com` | 43 |
| `tiktok.com` | 42 |
| `apple.com` | 41 |
| `akamaized.net` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `hubspot.com` | 27 |
| `reddit.com` | 26 |
| `epicgames.com` | 24 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `errorordufhwe.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus, ublock_badware |
| `d1hq2jdy5kdrma.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `adservergatewayprod.southcentralus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `collector-proxy-alb-2010247109.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2v1eccllptgg1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `smartadserver.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `matomo-coolmobility.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `onelogin.com` | `onelogin.com` | exact | hagezi_urlshortener |
| `campaign-tapad.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tr-shadow.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro_plus |
| `collect-prd-alb-539115803.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dcjg1gv1px1h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.in.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d3ubdcv1nz4dub.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `p5uspupjlh3l51.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `sentry.olkai.outlook.com` | `outlook.com` | subdomain | hagezi_pro_plus |
| `gstat.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `c.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d3mq5i5bxc3hns.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1hfbz0n5yb6ym.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `landingfrance.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_pro_plus |
| `leadin.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `an.facebook.com` | `facebook.com` | subdomain | hagezi_pro_plus |
| `mobile-telemetry-1356052157.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d13k7prax1yi04.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3ivwsjpaz07p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `edition-collector-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dufai4b1ap33z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-api.twitter.com` | `twitter.com` | subdomain | hagezi_pro_plus |
| `amplitude.zendesk.com` | `zendesk.com` | subdomain | hagezi_pro_plus |
| `d3ae4tlgqlgide.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1qrypy5hib3wm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dmeq7blex6x1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d.dropbox.com` | `dropbox.com` | subdomain | hagezi_pro_plus |
| `8992436063-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `djsoo8p407d6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3345
- exact popular domain: 0
- subdomain of popular: 3345
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1995 |
| `amazonaws.com` | 655 |
| `xiaomi.com` | 96 |
| `mi.com` | 51 |
| `azurewebsites.net` | 49 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 22 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `akamaized.net` | 18 |
| `amazon.com` | 17 |
| `azure.com` | 16 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `googleapis.com` | 9 |
| `spotify.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3pel2vlstnlu9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d27623md02evp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d8dcj5iif1uz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3t16rotvvsanj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2tm7b3g7gf7d5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `errorordufhwe.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `adservergatewayprod.southcentralus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_normal |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2kadvyeq051an.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1zw85ny9dtn37.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-new-analytics-asg-lb-1114140953.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2r7zxxp94uuq9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d204slsrhoah2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3f1m03rbb66gy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_normal |
| `otel-collector-live-pub-1182353078.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `kong07.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2uu46itxfd65q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-coolmobility.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `ddxwjtou7avz0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `newkste01a8f.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d19f0dp1dh77jq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-jp-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `campaign-tapad.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `voyadoanalytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `tr-shadow.snapchat.com` | `snapchat.com` | subdomain | hagezi_normal |
| `d3aicbrzoy14kh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d16saj1xvba76n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dcjg1gv1px1h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `realtime-signalr.roblox.com` | `roblox.com` | subdomain | hagezi_normal |
| `d2dsya5bkwoi1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2jp87c2eoduan.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads.in.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d3ubdcv1nz4dub.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2klx87bgzngce.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4723
- exact popular domain: 2
- subdomain of popular: 4721
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2150 |
| `amazonaws.com` | 1134 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 133 |
| `microsoft.com` | 120 |
| `live.com` | 90 |
| `azure.com` | 69 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `amazon.com` | 42 |
| `tiktok.com` | 42 |
| `google.com` | 40 |
| `apple.com` | 39 |
| `akamaized.net` | 38 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `hubspot.com` | 27 |
| `reddit.com` | 25 |
| `epicgames.com` | 24 |
| `fastly.net` | 22 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3t16rotvvsanj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2tm7b3g7gf7d5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `a19.g.akamai.net` | `akamai.net` | subdomain | hagezi_pro_plus |
| `errorordufhwe.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adservergatewayprod.southcentralus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2rjkjoraddx2p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-new-analytics-asg-lb-1114140953.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3f1m03rbb66gy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `collector-proxy-alb-2010247109.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2v1eccllptgg1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `smartadserver.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `vmss-clarity-ingest-eus2.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `matomo-coolmobility.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-jp-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `campaign-tapad.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `5rjmpws5csezv.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `voyadoanalytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `tr-shadow.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro_plus |
| `collect-prd-alb-539115803.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dcjg1gv1px1h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `realtime-signalr.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d2dsya5bkwoi1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.in.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d3ubdcv1nz4dub.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `p5uspupjlh3l51.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `sentry.olkai.outlook.com` | `outlook.com` | subdomain | hagezi_pro_plus |
| `gstat.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `c.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d31xqmzex8ubh8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d22ffr6srkd9zx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3mq5i5bxc3hns.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1hfbz0n5yb6ym.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adwords.corp.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `voyager-telemetry-poc-prod-415691916567.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1205
- exact popular domain: 0
- subdomain of popular: 1205
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 520 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 188 |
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
| `errorordufhwe.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, ublock_badware |
| `p5uspupjlh3l51.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1qrypy5hib3wm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1ismqgtp337lz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8992436063-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `roundcubecpanelsericebucketamazonconfiguration.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6912325284-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `waws-prod-blu-247-e7b3.eastus.cloudapp.azure.com` | `azure.com` | subdomain | stalkerware |
| `coursera-assessments.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `stokson.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `5213961186-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6782025430-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `the-mentor.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5273111095-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cooltours.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8621597056-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7962515780-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9s8gngj5fbxzou.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `fafafa1s.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `9562248514-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6112660006-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242911920-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5222837149-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8822082181-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dc44qjwal3p07.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5221701910-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `tradestrategy.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `tucker-group.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `7390005226-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `c3771637.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `nuel0crx.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `0x00000000000.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `5342651654-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1jx91fkjwii2q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `n8turz.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dm0toycgkhhzb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `amzn-aurbvviojo.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dyrfxuvraq0fk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `aamzn-amerburvs.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d8lmy5wyiokrq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |

## ultimate

- Candidates: 6245
- exact popular domain: 2
- subdomain of popular: 6243
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2349 |
| `amazonaws.com` | 1755 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 170 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `azure.com` | 69 |
| `apple.com` | 68 |
| `mi.com` | 61 |
| `akamaized.net` | 53 |
| `amazon.com` | 50 |
| `google.com` | 49 |
| `linkedin.com` | 47 |
| `tiktok.com` | 45 |
| `samsung.com` | 37 |
| `hubspot.com` | 29 |
| `fastly.net` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 25 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1n5jb3yqcxwp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `errorordufhwe.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate, ublock_badware |
| `adservergatewayprod.southcentralus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `logging.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `collector-proxy-alb-2010247109.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2v1eccllptgg1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads-api.vivo.com` | `vivo.com` | subdomain | hagezi_ultimate |
| `smartadserver.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `matomo-coolmobility.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `campaign-tapad.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tr-shadow.snapchat.com` | `snapchat.com` | subdomain | hagezi_ultimate |
| `collect-prd-alb-539115803.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dcjg1gv1px1h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads.in.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `d3ubdcv1nz4dub.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `p5uspupjlh3l51.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `sentry.olkai.outlook.com` | `outlook.com` | subdomain | hagezi_ultimate |
| `gstat.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `c.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d3mq5i5bxc3hns.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1hfbz0n5yb6ym.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `fortect-new-engine-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `landingfrance.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_ultimate |
| `leadin.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate |
| `an.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `mobile-telemetry-1356052157.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d13k7prax1yi04.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `edition-collector-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dufai4b1ap33z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads-api.twitter.com` | `twitter.com` | subdomain | hagezi_ultimate |
| `amplitude.zendesk.com` | `zendesk.com` | subdomain | hagezi_ultimate |
| `d1qrypy5hib3wm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate |
| `dmeq7blex6x1u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1ismqgtp337lz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d.dropbox.com` | `dropbox.com` | subdomain | hagezi_ultimate |
| `8992436063-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `djsoo8p407d6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `roundcubecpanelsericebucketamazonconfiguration.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

