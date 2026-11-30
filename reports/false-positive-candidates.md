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

- Candidates: 3794
- exact popular domain: 2
- subdomain of popular: 3792
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1997 |
| `amazonaws.com` | 699 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 86 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `amazon.com` | 36 |
| `apple.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 29 |
| `akamaized.net` | 25 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_pro |
| `d10vy5gom1ed53.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dualstack.vzw-analytics-elb-640016604.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `clientlog.portal.office.com` | `office.com` | subdomain | hagezi_pro |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adagiobanner.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1juimniehopp3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `fls-fe.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `d1spc7iz1ls2b1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ct.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro |
| `d9b5gfwt6p05u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `t4.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1rr5z16sjcy10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `t3.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1myn4ixnn41tz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1j818d3wapogd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `snowplowanhpxzk.dgzdjs0055.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `app-analytics-collector-1028745428.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2x0u7rtw4p89p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `unikrew-faceoff-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `analytics.spotify.com` | `spotify.com` | subdomain | hagezi_pro |
| `dojy0dg181308.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d49z64r3ud4kq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2lkw9p1eo8fp2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `admarvel.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `log2.spotify.com` | `spotify.com` | subdomain | hagezi_pro |
| `advertise.roblox.com` | `roblox.com` | subdomain | hagezi_pro |
| `d68pny6y1rwfr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `errors.stripe.com` | `stripe.com` | subdomain | hagezi_pro |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `posthog-us-ui-99921173.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dy2xcjk8s1dbz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d17ialcoirdn28.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `day13vh1xl0gh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dataplane.rum.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7756
- exact popular domain: 2
- subdomain of popular: 7754
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2569 |
| `amazonaws.com` | 1909 |
| `googleapis.com` | 566 |
| `xiaomi.com` | 272 |
| `azure.com` | 233 |
| `azurewebsites.net` | 186 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 99 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 69 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `pixel-empire-videos.s3-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `adagiobanner.s3.amazonaws.com` | `amazonaws.com` | subdomain | adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `cloud-speicher.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `cs.prd.msys.playstation.net` | `playstation.net` | subdomain | onehosts_xtra |
| `bz6prdapp01-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `snowplowanhpxzk.dgzdjs0055.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `8992624095-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `logs.ca-central-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `h5-ru.video.intl.xiaomi.com` | `xiaomi.com` | subdomain | onehosts_xtra |
| `unikrew-faceoff-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `analytics.spotify.com` | `spotify.com` | subdomain | hagezi_ultimate, oisd_big |
| `spytrac-app1.s3.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d185vdnhi9xfbl.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `metrics.icloud.com` | `icloud.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, awavenue, hagezi_ultimate, oisd_big, onehosts_xtra, peter_lowe, steven_black, turk_adlist, turkish_ad_hosts |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, ublock_badware |
| `d1ugea0fewof2r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `hk2sch130021360.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `tr.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `dgpp7fq3iorb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `d2uhnetoehh304.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `footprints-pa.googleapis.com` | `googleapis.com` | subdomain | anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `email-verlification-notice-129188-6f60cdda.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `dpg-ads-banners-prod-5cbbeba4.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dcfp34qvpnvzf.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `measurement.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d2d6cf2do9znht.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `beacons2-ipv4-516150149.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2nzjxafm0iowq.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `d2juccxzu13rax.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `ck-device-connection-log-eu.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `devisprox-media.s3-website-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big |
| `d204slsrhoah2f.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `ds6br8f5qp1u2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `d128wldt9dh6cv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, steven_black |
| `d34mus83rrufza.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, onehosts_xtra, shadowwhisperer_malware |
| `coinbasespromo.tumblr.com` | `tumblr.com` | subdomain | oisd_big |
| `tracing.roblox.com` | `roblox.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `analytics2-3-meride-tv.akamaized.net` | `akamaized.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |

## family

- Candidates: 5890
- exact popular domain: 6
- subdomain of popular: 5884
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2739 |
| `amazonaws.com` | 1180 |
| `googleapis.com` | 493 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 132 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `google.com` | 40 |
| `apple.com` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `epicgames.com` | 26 |
| `reddit.com` | 26 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `dualstack.vzw-analytics-elb-640016604.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adagiobanner.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `cloud-speicher.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1rr5z16sjcy10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `snowplowanhpxzk.dgzdjs0055.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ge-lao-shi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `dyt795dady5lj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `8992624095-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `6120009538-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `unikrew-faceoff-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `analytics.spotify.com` | `spotify.com` | subdomain | hagezi_pro_plus |
| `dojy0dg181308.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d17r09u85jydn7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_nsfw |
| `spytrac-app1.s3.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `d21u6ck15dstb2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `tajgx3wulxxhf14lzhqu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2r173wcohmi6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d185vdnhi9xfbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3lvr7yuk4uaui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.icloud.com` | `icloud.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `vn-adtech-beta-us-east-1-cortex.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_pro_plus, ublock_badware |
| `d1ugea0fewof2r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tr.facebook.com` | `facebook.com` | subdomain | hagezi_pro_plus |
| `dgpp7fq3iorb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2uhnetoehh304.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2mqdhonc9glku.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `email-verlification-notice-129188-6f60cdda.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `dpg-ads-banners-prod-5cbbeba4.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vs7logn-4q2f6u4mexz8.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `tracking-launcher-prod07.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_pro_plus |
| `dg4a0azpsxdt5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2d6cf2do9znht.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `beacons2-ipv4-516150149.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2nzjxafm0iowq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `wral-snowplow-collector-1139283751.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `attr-logs.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3203
- exact popular domain: 0
- subdomain of popular: 3203
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 580 |
| `xiaomi.com` | 71 |
| `mi.com` | 50 |
| `azurewebsites.net` | 46 |
| `samsung.com` | 40 |
| `microsoft.com` | 36 |
| `tiktok.com` | 36 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `apple.com` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
| `azure.com` | 15 |
| `fastly.net` | 14 |
| `google.com` | 14 |
| `ebay.com` | 8 |
| `googleapis.com` | 8 |
| `hubspot.com` | 8 |
| `substack.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_normal |
| `d10vy5gom1ed53.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dualstack.vzw-analytics-elb-640016604.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adagiobanner.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1juimniehopp3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1spc7iz1ls2b1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d9b5gfwt6p05u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `t4.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d1rr5z16sjcy10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `t3.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d1myn4ixnn41tz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1j818d3wapogd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `snowplowanhpxzk.dgzdjs0055.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `sanalytics.box.com` | `box.com` | subdomain | hagezi_normal |
| `app-analytics-collector-1028745428.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2x0u7rtw4p89p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `unikrew-faceoff-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `analytics.spotify.com` | `spotify.com` | subdomain | hagezi_normal |
| `dojy0dg181308.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d49z64r3ud4kq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2lkw9p1eo8fp2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `admarvel.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `log2.spotify.com` | `spotify.com` | subdomain | hagezi_normal |
| `advertise.roblox.com` | `roblox.com` | subdomain | hagezi_normal |
| `d68pny6y1rwfr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1dh1ip0i1pv81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `posthog-us-ui-99921173.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dy2xcjk8s1dbz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d17ialcoirdn28.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `day13vh1xl0gh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dataplane.rum.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2m94lbnm5w6s8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2r173wcohmi6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d185vdnhi9xfbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4467
- exact popular domain: 2
- subdomain of popular: 4465
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2125 |
| `amazonaws.com` | 942 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 124 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 44 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 37 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `epicgames.com` | 26 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `metrics.o-int.webex.com` | `webex.com` | subdomain | hagezi_pro_plus |
| `eh-gtm-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `adktracking02-1349985346.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d10vy5gom1ed53.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dualstack.vzw-analytics-elb-640016604.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `clientlog.portal.office.com` | `office.com` | subdomain | hagezi_pro_plus |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `adagiobanner.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1juimniehopp3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `fls-fe.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d1spc7iz1ls2b1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `ct.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro_plus |
| `d9b5gfwt6p05u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `brightdata-app-production-app-bucket.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `t4.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1rr5z16sjcy10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `realbusiness.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_pro_plus |
| `t3.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1myn4ixnn41tz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1j818d3wapogd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `snowplowanhpxzk.dgzdjs0055.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d29mvmlv0uf9l3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `app-analytics-collector-1028745428.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `wflwr-production-tracking.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2x0u7rtw4p89p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `unikrew-faceoff-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `analytics.spotify.com` | `spotify.com` | subdomain | hagezi_pro_plus |
| `dojy0dg181308.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-pdn-beta-eu-west-1-media-metrics.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d49z64r3ud4kq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `includemodal.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `d2lkw9p1eo8fp2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `admarvel.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `log2.spotify.com` | `spotify.com` | subdomain | hagezi_pro_plus |
| `d2il9fvx33nb2t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `advertise.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d68pny6y1rwfr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `errors.stripe.com` | `stripe.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2246
- exact popular domain: 0
- subdomain of popular: 2246
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1389 |
| `googleapis.com` | 444 |
| `amazonaws.com` | 363 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `slack.com` | 5 |
| `zendesk.com` | 5 |
| `azure.com` | 4 |
| `okta.com` | 2 |
| `tumblr.com` | 2 |
| `akamaized.net` | 1 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |
| `spotify.com` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `cloud-speicher.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `8992624095-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6120009538-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `spytrac-app1.s3.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `tajgx3wulxxhf14lzhqu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `dgpp7fq3iorb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2mqdhonc9glku.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `email-verlification-notice-129188-6f60cdda.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `vs7logn-4q2f6u4mexz8.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2d6cf2do9znht.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2nzjxafm0iowq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2juccxzu13rax.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d204slsrhoah2f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d128wldt9dh6cv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army |
| `5532412237-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1s8vtutufck9t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d34mus83rrufza.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `resources-real1df2382bbundle.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `6762627657-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9291014499-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3vw74hiy9xqtm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d14jbwx574vwye.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1e51ovcxdu97v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2bzw8l67tx95w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `elcore-api.azurewebsites.net` | `azurewebsites.net` | subdomain | stalkerware |
| `d1jnvfp2m6fzvq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6821781289-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3rjndf2qggsna.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `tradestrategy.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `d3p9nm1ictat1y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1zrs4deyai5xm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3q5i0g1zfzd69.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `d3bfricg2zhkdf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3qygewatvuv28.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `9910255032-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862827919-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6081
- exact popular domain: 2
- subdomain of popular: 6079
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2382 |
| `amazonaws.com` | 1566 |
| `googleapis.com` | 550 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 159 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 65 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `google.com` | 48 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `epicgames.com` | 27 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `pixel-empire-videos.s3-us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `z9ckwycnhdwj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dualstack.vzw-analytics-elb-640016604.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `adagiobanner.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `cloud-speicher.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1rr5z16sjcy10.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `snowplowanhpxzk.dgzdjs0055.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `8992624095-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6120009538-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `unikrew-faceoff-telemetry.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `analytics.spotify.com` | `spotify.com` | subdomain | hagezi_ultimate |
| `dojy0dg181308.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `spytrac-app1.s3.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `d31y1abh02y2oj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `tajgx3wulxxhf14lzhqu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `prebid-collector-lb-321145981.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2r173wcohmi6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d185vdnhi9xfbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3lvr7yuk4uaui.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `metrics.icloud.com` | `icloud.com` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-us-east-1-cortex.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_tif, hagezi_ultimate, ublock_badware |
| `d1ugea0fewof2r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tr.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `dgpp7fq3iorb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d2uhnetoehh304.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2mqdhonc9glku.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `footprints-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `email-verlification-notice-129188-6f60cdda.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dpg-ads-banners-prod-5cbbeba4.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vs7logn-4q2f6u4mexz8.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `tracking-launcher-prod07.ol.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `measurement.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d2d6cf2do9znht.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `beacons2-ipv4-516150149.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2nzjxafm0iowq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `wral-snowplow-collector-1139283751.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `attr-logs.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2juccxzu13rax.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `iadsdk.apple.com` | `apple.com` | subdomain | hagezi_ultimate |

