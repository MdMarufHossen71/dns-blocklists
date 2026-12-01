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

- Candidates: 3790
- exact popular domain: 2
- subdomain of popular: 3788
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1995 |
| `amazonaws.com` | 697 |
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
| `in.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `analyticsinsights-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `fingerprinting36542.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `amazon-adsystem.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `snowplow-collector-load-balancer-156346584.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3qinhqny4thfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3oy68whu51rnt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2nxi61n77zqpl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `iot-logser.realme.com` | `realme.com` | subdomain | hagezi_pro |
| `d12czbu0tltgqq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `insights.doordash.com` | `doordash.com` | subdomain | hagezi_pro |
| `d3gi6isrskhoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `b-077303711312-telemetry.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dpd9yiocsyy6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `us6-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d1ou8n65t6oyh4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1i2v9a8xom2hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1betjlqogdr97.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dpg-ads-banners-prod-5cbbeba4.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1ha41wacubcnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `changelog-do-metrics-filter-followup.preview.developers.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_pro |
| `d1z1vj4sd251u9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vaiivciv.telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `sp2-collector-lb-303005345.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d6deij4k3ikap.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2n2xdxvkri1jk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d17razj7klcrmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-adtech-beta-infrastructure.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dp45nhyltt487.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2rsvcm1r8uvmf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1vqm5k0hezeau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7772
- exact popular domain: 2
- subdomain of popular: 7770
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2585 |
| `amazonaws.com` | 1921 |
| `googleapis.com` | 567 |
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
| `log.ad.xiaomi.com` | `xiaomi.com` | subdomain | abpvn, awavenue, steven_black |
| `dacvuskohga7w.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d3vt96ycti6xkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `web-security-reports.services.atlassian.com` | `atlassian.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1ha41wacubcnb.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware, youslist |
| `vav5zt1csp9hzgg.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `moat-ads.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `vn-adtech-beta-us-east-1-backend-creative.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `incoming.telemetry.mozilla.org` | `mozilla.org` | subdomain | abpvn, adguard_dns_filter, adrules_china, peter_lowe, steven_black |
| `heuristic-poitras-93c7e2.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `cloudprofiler.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d1p7elpjrt6qav.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `kiybdhzql-g.global.ssl.fastly.net` | `fastly.net` | subdomain | onehosts_xtra |
| `pnq20prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `vn-adtech-prod-us-east-1-frontend.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `by1prdapp02-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `frosty-bore.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `cta-redirect.hubspot.com` | `hubspot.com` | subdomain | onehosts_xtra |
| `d2lmura4qilvko.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d2pa5pbpozeh1f.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `xbasugigqiuegiwqdbsx.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, ublock_badware |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `gvx01prdapp01-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `email.gh-mail.cloudflare.com` | `cloudflare.com` | subdomain | onehosts_xtra |
| `intra-frostbank-web-staging.azurewebsites.net` | `azurewebsites.net` | subdomain | oisd_big, phishing_army, phishing_filter |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `jnswire.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6391872545-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `xmlconfig.ltassrv.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `sgp-appstore-global-quic-s6tn1dt-0bee020b86358d85.elb.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `stats.shopify.com` | `shopify.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `adserver-vpc-alb-0-2075095491.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `6783113001-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `smetrics.sony.com` | `sony.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, onehosts_xtra |
| `dig8srs7dv7t5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `server-54-230-216-203.mrs50.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `dykwdhfiuha6l.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `matomo-322487141.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3ec0pbimicc4r.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |

## family

- Candidates: 5878
- exact popular domain: 6
- subdomain of popular: 5872
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2740 |
| `amazonaws.com` | 1169 |
| `googleapis.com` | 494 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `google.com` | 40 |
| `apple.com` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 18 |
| `epicgames.com` | 14 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3qinhqny4thfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `web-security-reports.services.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro_plus |
| `d1ha41wacubcnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `sp2-collector-lb-303005345.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `vav5zt1csp9hzgg.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `master-shopify-tracker.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-backend-creative.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads.snapchat.com` | `snapchat.com` | subdomain | hagezi_pro_plus |
| `incoming.telemetry.mozilla.org` | `mozilla.org` | subdomain | peter_lowe |
| `d2zuksqaom3fkp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1p7elpjrt6qav.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `nova-collector-1192479543.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-frontend.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1ke1td7rfeud7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d8bsqfpnw46ux.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1ymdb2ohwfdof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2lmura4qilvko.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dhrhzii89gpwo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `tapdaq-adverts.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `xbasugigqiuegiwqdbsx.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus, ublock_badware |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adwombat-services-470191665.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `desv383oqqc0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d370pv1i0ks4ah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-ad-quality.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `intra-frostbank-web-staging.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `6391872545-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dgs6f4l7ftt5u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d10lv7w3g0jvk9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `stats.shopify.com` | `shopify.com` | subdomain | hagezi_pro_plus |
| `6783113001-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |

## lite

- Candidates: 3199
- exact popular domain: 0
- subdomain of popular: 3199
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1981 |
| `amazonaws.com` | 578 |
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
| `in.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `fingerprinting36542.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `amazon-adsystem.amazon.com` | `amazon.com` | subdomain | hagezi_normal |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `snowplow-collector-load-balancer-156346584.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3qinhqny4thfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3oy68whu51rnt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2nxi61n77zqpl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `iot-logser.realme.com` | `realme.com` | subdomain | hagezi_normal |
| `d12czbu0tltgqq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `insights.doordash.com` | `doordash.com` | subdomain | hagezi_normal |
| `d3gi6isrskhoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `b-077303711312-telemetry.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dpd9yiocsyy6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ou8n65t6oyh4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1i2v9a8xom2hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1betjlqogdr97.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dpg-ads-banners-prod-5cbbeba4.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1ha41wacubcnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `changelog-do-metrics-filter-followup.preview.developers.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_normal |
| `d1z1vj4sd251u9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `sp2-collector-lb-303005345.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d6deij4k3ikap.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2n2xdxvkri1jk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d17razj7klcrmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-infrastructure.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dp45nhyltt487.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2rsvcm1r8uvmf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1vqm5k0hezeau.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `metrics.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `image.cdn.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d3prygw1dnamj9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3codndcrka2un.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4456
- exact popular domain: 2
- subdomain of popular: 4454
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2124 |
| `amazonaws.com` | 935 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 128 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 37 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `hubspot.com` | 18 |
| `epicgames.com` | 14 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `in.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d3icekm41k795y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `analyticsinsights-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `fingerprinting36542.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `amazon-adsystem.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `prod-sentry-244559525.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d27x580xb9ao1l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `snowplow-collector-load-balancer-156346584.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3qinhqny4thfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3oy68whu51rnt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `vn-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d2nxi61n77zqpl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iot-logser.realme.com` | `realme.com` | subdomain | hagezi_pro_plus |
| `d12czbu0tltgqq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `vmss-clarity-ingest-eus-g.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `insights.doordash.com` | `doordash.com` | subdomain | hagezi_pro_plus |
| `webinsight.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3gi6isrskhoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `b-077303711312-telemetry.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dpd9yiocsyy6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `us6-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `eu-mobile.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d1ou8n65t6oyh4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1bl8bfaqefxg9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `web-security-reports.services.atlassian.com` | `atlassian.com` | subdomain | hagezi_pro_plus |
| `d1i2v9a8xom2hy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1betjlqogdr97.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dpg-ads-banners-prod-5cbbeba4.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1ha41wacubcnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `changelog-do-metrics-filter-followup.preview.developers.cloudflare.com` | `cloudflare.com` | subdomain | hagezi_pro_plus |
| `d1z1vj4sd251u9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `sp2-collector-lb-303005345.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d6deij4k3ikap.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2n2xdxvkri1jk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d17razj7klcrmv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |

## security

- Candidates: 2291
- exact popular domain: 0
- subdomain of popular: 2291
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1406 |
| `googleapis.com` | 445 |
| `amazonaws.com` | 392 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `slack.com` | 5 |
| `zendesk.com` | 5 |
| `azure.com` | 4 |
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
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3qinhqny4thfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3vt96ycti6xkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1ha41wacubcnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `vav5zt1csp9hzgg.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1p7elpjrt6qav.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d8bsqfpnw46ux.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2lmura4qilvko.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dhrhzii89gpwo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `xbasugigqiuegiwqdbsx.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, ublock_badware |
| `intra-frostbank-web-staging.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `jnswire.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6391872545-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d10lv7w3g0jvk9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6783113001-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dig8srs7dv7t5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8992717980-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dykwdhfiuha6l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3ec0pbimicc4r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3t9wb555jg65y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5261286564-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d36zfztxfflmqo.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `d3a49eam5ump99.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `uihguxda893-uy-zns3i.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `o3agppvworjle.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dfjlgfb4lxka5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2mu21rusbquhj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dwebwj8qthne8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dpdlwahh-z9eg4kva.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5372585531-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2f4zpg1mgzwov.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `pnacarmiuni.s3.ap-northeast-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `newupdate574573674.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7393710830-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6111
- exact popular domain: 2
- subdomain of popular: 6109
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2400 |
| `amazonaws.com` | 1583 |
| `googleapis.com` | 551 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 162 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 65 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 59 |
| `google.com` | 48 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `spotify.com` | 22 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `partner-service.spotify.com` | `spotify.com` | subdomain | hagezi_ultimate |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2byrpuyl3x3q4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d3qinhqny4thfo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d3vt96ycti6xkb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `accesspoints.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `web-security-reports.services.atlassian.com` | `atlassian.com` | subdomain | hagezi_ultimate |
| `d1ha41wacubcnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d2vorijeeka2cf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `sp2-collector-lb-303005345.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3u5zn5k9864p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d32my1g7y42nkk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `vav5zt1csp9hzgg.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `master-shopify-tracker.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-us-east-1-backend-creative.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ads.snapchat.com` | `snapchat.com` | subdomain | hagezi_ultimate |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cloudprofiler.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d1p7elpjrt6qav.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `nova-collector-1192479543.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vn-adtech-prod-us-east-1-frontend.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1a3jb5hjny5s4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d8bsqfpnw46ux.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d2lmura4qilvko.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `dhrhzii89gpwo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `tapdaq-adverts.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_ultimate |
| `xbasugigqiuegiwqdbsx.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate, ublock_badware |
| `d2vl0gdro49u3c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `adwombat-services-470191665.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `desv383oqqc0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d370pv1i0ks4ah.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vn-adtech-beta-us-east-1-ad-quality.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `snapmaker-client-log-prod.s3.us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `intra-frostbank-web-staging.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army, phishing_filter |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `jnswire.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6391872545-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `searchpromo-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d10lv7w3g0jvk9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |

