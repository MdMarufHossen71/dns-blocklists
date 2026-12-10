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

- Candidates: 3761
- exact popular domain: 2
- subdomain of popular: 3759
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2001 |
| `amazonaws.com` | 691 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 62 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `googleapis.com` | 35 |
| `amazon.com` | 34 |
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
| `vn-pdn-prod-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `beacons2-dual-1190961688.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3a781y1fb2dm6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `seao.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `dvh66m0o7et0z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `du8783wkf05yr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dataplane.rum.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `tgtus1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d2906506rwyvg2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3h2eyuxrf2jr9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1cr9zxt7u0sgu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `azq0yqtjd.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `alb-snowplow-collector-1162019701.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `do6256x8ae75.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2ibu2ug0mt5qp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1qqddufal4d58.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dsghhbqey6ytg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `outbrain.map.fastly.net` | `fastly.net` | subdomain | hagezi_pro |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dxkkb5tytkivf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d138am4hd4ke4y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prod-ew1-telemetry-cs-bucket.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1dtl43j681tft.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro |
| `d3m6crjuedf6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dc5k8fg5ioc8s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gimp.zendesk.com` | `zendesk.com` | subdomain | scamblocklist |
| `lp.apac.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `ads.reddit.com` | `reddit.com` | subdomain | hagezi_pro |
| `prd-eus2-rc-df-analytics-gtm.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `duzt6rhr7wo8p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `tk.d.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `webtracking-azfun-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `pixel-lb-1641086380.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3p8zr0ffa9t17.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_pro |
| `d1wbjksx0xxdn3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7607
- exact popular domain: 2
- subdomain of popular: 7605
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2525 |
| `amazonaws.com` | 1852 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 231 |
| `azurewebsites.net` | 183 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 70 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `seao.business.samsung.com` | `samsung.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `alb-snowplow-collector-1162019701.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dxkkb5tytkivf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `dc5k8fg5ioc8s.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `pixel-point-website.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `diagnostics-eudb.office.com` | `office.com` | subdomain | hagezi_ultimate |
| `prod-ash-beacon-1960876484.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |
| `metrics-sbg.o.webex.com` | `webex.com` | subdomain | onehosts_xtra |
| `d1wjz6mrey9f5v.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `d3fr49y3ejekk5.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `rum26.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `di2xwvxz1jrvu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate |
| `rum.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `orsfs.di.runestone.samsung.com` | `samsung.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2n5v45616cm6u.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1bf1sb7ks8ojo.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dppesulohfqre.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `d38fey2d93vryi.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adrules_china, hagezi_ultimate, onehosts_xtra |
| `nwastr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `gmt-service-lb-tagging-2056181623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `newkste10f57.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2t63xuowhr5jl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `hk2sch130020723.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `d1ev866ubw90c6.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `5213961186-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2yqd6s4llxprx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d261u4g5nqprix.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, frellwit_swedish, hagezi_ultimate, oisd_big |
| `c9-personalized-ads-service-fe.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `metrics.np.cdceject-sideswipe.cbae.dev.use1a.on.epicgames.com` | `epicgames.com` | subdomain | hagezi_ultimate |
| `stocks-analytics-events.apple.com` | `apple.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, hagezi_ultimate, onehosts_xtra, steven_black |
| `d3otiqb4j0158.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ck-bt.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, urlhaus |
| `d14p8nzdvd75ly.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `7393710830-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `prod-databridge-external-alb-465168837.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d12tu1kocp8e8u.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1yt8zt4633tzi.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, hagezi_ultimate, oisd_big, onehosts_xtra, youslist |
| `hk2sch130021440.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `demkc32bq01ah.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |

## family

- Candidates: 5838
- exact popular domain: 6
- subdomain of popular: 5832
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2730 |
| `amazonaws.com` | 1168 |
| `googleapis.com` | 497 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 67 |
| `fastly.net` | 66 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `apple.com` | 41 |
| `amazon.com` | 40 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 18 |
| `epicgames.com` | 16 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3a781y1fb2dm6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `seao.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `alb-snowplow-collector-1162019701.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `do6256x8ae75.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3afnee9qjz3p7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `mixpanel.slack.com` | `slack.com` | subdomain | hagezi_pro_plus |
| `d187vhbihxzcus.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1hwgqswo3ntzz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `dxkkb5tytkivf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d21xg0yuq8irzv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `hinge-ue1-prod-cli-public-downloads.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_dating |
| `dc5k8fg5ioc8s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3fhvnjr3zmab2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `ad.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `d1wjz6mrey9f5v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ampcid.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d1a9ce6x1iba5r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `rum26.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `measure.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `di2xwvxz1jrvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `admob.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `rum.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `live.applicationinsights.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `orsfs.di.runestone.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `sgp-ads-heytapmobi-pubgw-819691514.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dyodrs1kxvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `seeklovenet.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_dating |
| `d2n5v45616cm6u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vmss-clarity-ingest-eus-f.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d1bf1sb7ks8ojo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dppesulohfqre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d38fey2d93vryi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `nwastr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `gmt-service-lb-tagging-2056181623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1u46mnruerycz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d18xcs94twaq85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2t63xuowhr5jl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `client-logger.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_pro_plus |
| `d3bl9aaakgd5ko.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |

## lite

- Candidates: 3199
- exact popular domain: 0
- subdomain of popular: 3199
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1985 |
| `amazonaws.com` | 579 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 47 |
| `mi.com` | 46 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 14 |
| `fastly.net` | 14 |
| `google.com` | 14 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `substack.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vn-pdn-prod-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3a781y1fb2dm6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `seao.business.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `dvh66m0o7et0z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `du8783wkf05yr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dataplane.rum.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2906506rwyvg2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3h2eyuxrf2jr9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1cr9zxt7u0sgu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `alb-snowplow-collector-1162019701.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `do6256x8ae75.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ibu2ug0mt5qp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1qqddufal4d58.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dsghhbqey6ytg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `outbrain.map.fastly.net` | `fastly.net` | subdomain | hagezi_normal |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dxkkb5tytkivf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d138am4hd4ke4y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-ew1-telemetry-cs-bucket.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1dtl43j681tft.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_normal |
| `d3m6crjuedf6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dc5k8fg5ioc8s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `lp.apac.business.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `prd-eus2-rc-df-analytics-gtm.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `duzt6rhr7wo8p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tk.d.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `webtracking-azfun-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `iot-ru-logser.realme.com` | `realme.com` | subdomain | hagezi_normal |
| `d1wbjksx0xxdn3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dbcdqp72lzmvj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2r7zxxp94uuq9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d6wzv57amlrv3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ad.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `dc8na2hxrj29i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `w10-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `d1wjz6mrey9f5v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4410
- exact popular domain: 2
- subdomain of popular: 4408
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2117 |
| `amazonaws.com` | 928 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 128 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 64 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 39 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `hubspot.com` | 18 |
| `epicgames.com` | 16 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vn-pdn-prod-us-east-1-media-metrics.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `beacons2-dual-1190961688.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3a781y1fb2dm6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `seao.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `dvh66m0o7et0z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `du8783wkf05yr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dataplane.rum.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tgtus1-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d2906506rwyvg2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3h2eyuxrf2jr9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1cr9zxt7u0sgu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `azq0yqtjd.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `alb-snowplow-collector-1162019701.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `elq.ansible.com` | `ansible.com` | subdomain | hagezi_pro_plus |
| `do6256x8ae75.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ibu2ug0mt5qp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `applicationinsights.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d1qqddufal4d58.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dsghhbqey6ytg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `outbrain.map.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `mixpanel.slack.com` | `slack.com` | subdomain | hagezi_pro_plus |
| `iseller-app-logs.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dxkkb5tytkivf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d138am4hd4ke4y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-ew1-telemetry-cs-bucket.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `nzme-ads-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1dtl43j681tft.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `feedback.search.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `confiant-integrations.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `d3m6crjuedf6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dc5k8fg5ioc8s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gimp.zendesk.com` | `zendesk.com` | subdomain | scamblocklist |
| `lp.apac.business.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `ads.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `prd-eus2-rc-df-analytics-gtm.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `tdk-tags.s3-ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1056
- exact popular domain: 0
- subdomain of popular: 1056
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 448 |
| `amazonaws.com` | 383 |
| `cloudfront.net` | 178 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `nwastr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `newkste10f57.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `drdjvzvgzo9za.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7393710830-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5213961186-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `microsoftsignin.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `ck-bt.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `7393710830-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `uhu7e035.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5221237789-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5273052211-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ds2r9mr2r4h38.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `email-verlification-notice-129233-7c0b1e80.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `webpublic.substack.com` | `substack.com` | subdomain | hagezi_tif, ublock_badware |
| `8522573785-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6912325284-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `skyprep-filepicker-uploads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dognis1vwlcfz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1e5t7h3ph1fpq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `uhu53735.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `iuytrewsdfghjioiuygfewsdxcvhjkuiytrewsdfcgvhjhgf.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5261286564-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `z55gxbf0bb.execute-api.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `vast2-dual-124287323.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `c3771637.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `h0j99c1ka032mamd84hd.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6772301319-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `2530276768-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6762330791-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7891736745-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dzu5p9pd5q24b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d37zr0io1n6err.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army |
| `nchfoja.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7352886779-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `korporacjaradex-pl.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `v4vw4ytvo4.execute-api.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `dysuze6ljcmcr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6912325284-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7922199315-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `be-at-home.s3.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |

## ultimate

- Candidates: 5922
- exact popular domain: 2
- subdomain of popular: 5920
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2320 |
| `amazonaws.com` | 1514 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 160 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 66 |
| `azure.com` | 64 |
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
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3a781y1fb2dm6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `seao.business.samsung.com` | `samsung.com` | subdomain | hagezi_ultimate |
| `alb-snowplow-collector-1162019701.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `do6256x8ae75.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mixpanel.slack.com` | `slack.com` | subdomain | hagezi_ultimate |
| `dxkkb5tytkivf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dc5k8fg5ioc8s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `pixel-point-website.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `prod-aps1-sb-affiliate-tracking-conversion-data.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `diagnostics-eudb.office.com` | `office.com` | subdomain | hagezi_ultimate |
| `ad.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1wjz6mrey9f5v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ampcid.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `rum26.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `measure.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `di2xwvxz1jrvu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `admob.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `rum.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `orsfs.di.runestone.samsung.com` | `samsung.com` | subdomain | hagezi_ultimate |
| `sgp-ads-heytapmobi-pubgw-819691514.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2n5v45616cm6u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vmss-clarity-ingest-eus-f.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `d1bf1sb7ks8ojo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `cirrus-full-snapshots-track-csv-v1-0-eu-south-2-prod.s3.eu-south-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dppesulohfqre.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d38fey2d93vryi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `nwastr.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `gmt-service-lb-tagging-2056181623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `newkste10f57.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2t63xuowhr5jl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `client-logger.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_ultimate |
| `d1ev866ubw90c6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `collector.github.com` | `github.com` | subdomain | hagezi_ultimate |
| `drdjvzvgzo9za.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7393710830-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ps.azurewaf.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `d21f25e9uvddd7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `5213961186-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2yqd6s4llxprx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

