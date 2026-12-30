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

- Candidates: 3978
- exact popular domain: 2
- subdomain of popular: 3976
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2019 |
| `amazonaws.com` | 887 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 59 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `apple.com` | 36 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 30 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `akamaized.net` | 19 |
| `azure.com` | 16 |
| `fastly.net` | 16 |
| `spotify.com` | 15 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `adpublisher.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `gallery.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1tafuajjg33f8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `data-lake-api.internet.apps.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `ads-production-public.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `usc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d1t1fxgxazche8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `global-ad-extranet-pri-azpn.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `xayekpy2mf5mfxw.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1pozdfelzfhyt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3hnq31zdoi8ks.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `server-108-138-199-8.mxp64.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2ob6t3bgjo11t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2mlls8dsnofna.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1ugiptma3cglb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro |
| `it.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `vip-api.xmpush.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `dvc8653ec6uyk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ieonline.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d2nuj85jf6t0f3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1sytkg9v37f5q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2xng9e6gymuzr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2oy22m6xey08r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2fbvay81k4ji3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1qggq1at2gusn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3pvcolmug0tz6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `talkback-reports.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro |
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ads.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d1xw8yqtkk9ae5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `api-adservices.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `errors.stripe.com` | `stripe.com` | subdomain | hagezi_pro |
| `d3gi6isrskhoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `beacons2-dual-1190961688.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7971
- exact popular domain: 2
- subdomain of popular: 7969
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2568 |
| `amazonaws.com` | 2117 |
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
| `vmss-clarity-tag-sln.switzerlandnorth.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1pozdfelzfhyt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `pnq22prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `firebaseinstallations.googleapis.com` | `googleapis.com` | subdomain | onehosts_xtra |
| `click.zoom.com` | `zoom.com` | subdomain | onehosts_xtra |
| `corp.sts.microsoft.com` | `microsoft.com` | subdomain | adrules_china, anti_ad_china |
| `1182277416-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8992909857-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2xng9e6gymuzr.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `hk2sch130022035.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `mds.csx.sony.com` | `sony.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `driver-analytics-web-service.azurewebsites.net` | `azurewebsites.net` | subdomain | onehosts_xtra |
| `talkback-reports.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `analytics-vipui-alb-659721234.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `content-analyticsdata.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d59gpuqareznf.cloudfront.net` | `cloudfront.net` | subdomain | adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `track.box.com` | `box.com` | subdomain | hagezi_ultimate |
| `sharepontdoc.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d16saj1xvba76n.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `admob.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `origin-tracker.githubusercontent.com` | `githubusercontent.com` | subdomain | hagezi_ultimate |
| `metrics.roblox.com` | `roblox.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra, steven_black |
| `d2wbr3tthrn9lu.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1wfhywg7qee26.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `rw-yieldmo-com-1673518954.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `za.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `logs.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `audiencelab-sdk-backend-1051822917.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d24a1q42xt7oz9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tdk-tags.s3-ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3vp85u5z4wlqf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d7po8h5dek3wm.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `infinitedata-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `dxz5jxhrrzigf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dpl-pr-googletm-tagging-1717453208.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `aws-cloudtrail-logs-603132957376-98872be4.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `staging.rollback.log.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `do67etikr7pwz.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |

## family

- Candidates: 6168
- exact popular domain: 6
- subdomain of popular: 6162
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2803 |
| `amazonaws.com` | 1356 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 143 |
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
| `hubspot.com` | 28 |
| `reddit.com` | 26 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vmss-clarity-tag-sln.switzerlandnorth.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `xayekpy2mf5mfxw.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1pozdfelzfhyt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ob6t3bgjo11t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `1182277416-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `8992909857-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d2xng9e6gymuzr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mds.csx.sony.com` | `sony.com` | subdomain | hagezi_pro_plus |
| `talkback-reports.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d2veheavfolhls.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `api-adservices.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `rail.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_pro_plus |
| `analytics-vipui-alb-659721234.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-deployment.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `clarity-ingest-eus2-sc.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `content-analyticsdata.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_pro_plus |
| `d59gpuqareznf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `5242990440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `track.box.com` | `box.com` | subdomain | hagezi_pro_plus |
| `d26x5ounzdjojj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d16saj1xvba76n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sgtus1-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `admob.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d18t35yyry2k49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-tap-automation.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dk8ppttyqe644.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d2wbr3tthrn9lu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rw-yieldmo-com-1673518954.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1f9x963ud6u7a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3d52lhoy0sh2w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `za.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `audiencelab-sdk-backend-1051822917.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dl7g9llrghqi1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d24a1q42xt7oz9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1kvy51zounghe.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tdk-tags.s3-ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3408
- exact popular domain: 0
- subdomain of popular: 3408
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1996 |
| `amazonaws.com` | 643 |
| `xiaomi.com` | 157 |
| `mi.com` | 54 |
| `azurewebsites.net` | 48 |
| `microsoft.com` | 48 |
| `samsung.com` | 40 |
| `tiktok.com` | 35 |
| `apple.com` | 21 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 18 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `akamaized.net` | 15 |
| `azure.com` | 15 |
| `spotify.com` | 10 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `pagead.l.google.com` | `google.com` | subdomain | hagezi_normal |
| `adpublisher.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `gallery.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d1tafuajjg33f8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `data-lake-api.internet.apps.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `ads-production-public.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1t1fxgxazche8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `global-ad-extranet-pri-azpn.alb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d1pozdfelzfhyt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3hnq31zdoi8ks.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ob6t3bgjo11t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2mlls8dsnofna.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ugiptma3cglb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads.mozilla.org` | `mozilla.org` | subdomain | hagezi_normal |
| `it.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `vip-api.xmpush.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `dvc8653ec6uyk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2nuj85jf6t0f3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1sytkg9v37f5q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2xng9e6gymuzr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2oy22m6xey08r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mobile-collector-origin.newrelic.com` | `newrelic.com` | subdomain | hagezi_normal |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2fbvay81k4ji3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1qggq1at2gusn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3pvcolmug0tz6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d1xw8yqtkk9ae5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `api-adservices.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `smetrics.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_normal |
| `d3gi6isrskhoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3p0gayswgyxdw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-deployment.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2c2pscv8ayc0e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ogads-pa.clients6.google.com` | `google.com` | subdomain | hagezi_normal |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_normal |
| `d59gpuqareznf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4711
- exact popular domain: 2
- subdomain of popular: 4709
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2163 |
| `amazonaws.com` | 1118 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 133 |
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
| `hubspot.com` | 28 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gallery.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `vmss-clarity-tag-sln.switzerlandnorth.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `usc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `xayekpy2mf5mfxw.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1pozdfelzfhyt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ob6t3bgjo11t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2mlls8dsnofna.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1ugiptma3cglb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `vip-api.xmpush.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dvc8653ec6uyk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2nuj85jf6t0f3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2xng9e6gymuzr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mds.csx.sony.com` | `sony.com` | subdomain | hagezi_pro_plus |
| `d2u2lv2h6u18yc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3pvcolmug0tz6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `talkback-reports.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro_plus |
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1xw8yqtkk9ae5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `api-adservices.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `rail.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_pro_plus |
| `analytics-vipui-alb-659721234.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3p0gayswgyxdw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-deployment.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `clarity-ingest-eus2-sc.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `content-analyticsdata.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_pro_plus |
| `d59gpuqareznf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `track.box.com` | `box.com` | subdomain | hagezi_pro_plus |
| `d26x5ounzdjojj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d16saj1xvba76n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sgtus1-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `admob.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `alpha-19298661.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2pppxxtaciku9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3nel6rcmq5lzw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d183xvcith22ty.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d18t35yyry2k49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1242
- exact popular domain: 0
- subdomain of popular: 1242
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 549 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 199 |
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
| `xayekpy2mf5mfxw.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `1182277416-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8992909857-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242990440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `sharepontdoc.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `7393710830-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242678688-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `jxa0xelq0d0xvb5zauoc.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6120009538-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `email-verlification-notice-129227-f4681364.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `newksted75f1.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `lqpzgy069obr2exfm1du.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `koitushinterneinnehmen.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | ublock_badware |
| `5213941404-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5221237789-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `4660389650-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6762385705-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `amzn-defrvdfcss.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7352593439-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `mhfri3nwiw3b1ka.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `dfrs12kz9qye2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `adobe-viewer-v3.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `acapros-app.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `4nt68vnmdk5zszn5.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d3g4zswpacwtfb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, stalkerware |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `uniproject.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `8862956835-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `terranovaoutdoorliving.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d20pfv8rjbr1n6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7121211343-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `v4vw4ytvo4.execute-api.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `5252351090-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `pandoramain-1794008345.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `pcappstore.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `rdr-nu1x2cr7-gustngale.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `7393974552-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `souzacambos.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2bzw8l67tx95w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `c0383q7i1a1pj98fkdrb.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6310
- exact popular domain: 2
- subdomain of popular: 6308
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2377 |
| `amazonaws.com` | 1785 |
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
| `vmss-clarity-tag-sln.switzerlandnorth.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `xayekpy2mf5mfxw.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1pozdfelzfhyt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2ob6t3bgjo11t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `1182277416-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8992909857-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2xng9e6gymuzr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mds.csx.sony.com` | `sony.com` | subdomain | hagezi_ultimate |
| `talkback-reports.mozilla.org` | `mozilla.org` | subdomain | hagezi_ultimate |
| `advertising-api.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `vn-adtech-prod-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `api-adservices.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `rail.bankofamerica.com` | `bankofamerica.com` | subdomain | hagezi_ultimate |
| `analytics-vipui-alb-659721234.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-us-east-1-deployment.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `clarity-ingest-eus2-sc.eastus2.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `content-analyticsdata.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_ultimate |
| `d59gpuqareznf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vmc-logs-irl-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5242990440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `track.box.com` | `box.com` | subdomain | hagezi_ultimate |
| `d26x5ounzdjojj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `sharepontdoc.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d16saj1xvba76n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `sgtus1-excel-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `admob.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d18t35yyry2k49.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vn-adtech-prod-us-east-1-tap-automation.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dk8ppttyqe644.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `origin-tracker.githubusercontent.com` | `githubusercontent.com` | subdomain | hagezi_ultimate |
| `metrics.roblox.com` | `roblox.com` | subdomain | hagezi_ultimate |
| `d2wbr3tthrn9lu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rw-yieldmo-com-1673518954.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1f9x963ud6u7a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3d52lhoy0sh2w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `za.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `audiencelab-sdk-backend-1051822917.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dl7g9llrghqi1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d24a1q42xt7oz9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

