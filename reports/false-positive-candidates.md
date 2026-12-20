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

- Candidates: 3836
- exact popular domain: 2
- subdomain of popular: 3834
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2006 |
| `amazonaws.com` | 759 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 34 |
| `googleapis.com` | 34 |
| `google.com` | 30 |
| `linkedin.com` | 26 |
| `akamaized.net` | 24 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dpirwgljl6cjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d28y0kgqlw9ulu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `3destate-analytics-prd-ggf0dthchue5c3b7.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `d1856n6bep9gel.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `alb-matomo-vls-1559573071.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3t87ooo0697p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1zhmd1pxxxajf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d35his8u160id3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `d31y97ze264gaa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `bigdata.ssp.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `d2vptth0euqbxm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `amazon-adsystem.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rtb-us-west.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `d32z5ni8t5127x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d19oo8r6k9oumb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3nj94pigtgs7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rdr-nu1x2cr7-gustngale.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `ddlh1467paih3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d11hjbdxxtogg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1uc64ype5braa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3so0g2pxg0u5a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `uhjgiysb.telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d3pel2vlstnlu9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dvbee3zterhof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2jsvulelid3e4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_pro |
| `t-antenna.asana.com` | `asana.com` | subdomain | hagezi_pro |
| `talkback.mozilla.org` | `mozilla.org` | subdomain | hagezi_pro |
| `ams-pageview-public.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d18e74vjvmvza1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2t77mnxyo7adj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7765
- exact popular domain: 2
- subdomain of popular: 7763
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2518 |
| `amazonaws.com` | 1978 |
| `googleapis.com` | 571 |
| `xiaomi.com` | 240 |
| `azure.com` | 235 |
| `azurewebsites.net` | 196 |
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
| `waw20prdapp01-canary.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d31y97ze264gaa.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `d1krvc3meyvigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rum.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d3nj94pigtgs7y.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `vn-adtech-prod-us-east-1-cortex.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ddlh1467paih3.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `hk2sch130021726.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `extranet.ap-southeast-1.miui-l7-feedback.qkou0akepj.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `iseller-app-logs.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `gtm.wise.com` | `wise.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `l4-metrics-agent-s0-7c551d28c9ca34fc.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dwr3zytn850g.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `6192061962-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `rum.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `gtp-mktg.booking.com` | `booking.com` | subdomain | hagezi_ultimate |
| `dodk8rb03jif9.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `a1838.dscw154.akamai.net` | `akamai.net` | subdomain | onehosts_xtra |
| `www.axvznuamykgj4e.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |
| `atea-nordic-sgtm.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `analytics.python.org` | `python.org` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `cae8pwvkdvz9lysyfx2j.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d1n3tk65esqc4k.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `appenginereporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `dt-external-217593033.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `7393974552-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `gh-prod-umami-grubhub.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1dtl43j681tft.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dkyp75kj7ldlr.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `fp.advertising.microsoft.com` | `microsoft.com` | subdomain | abpvn |
| `09rzc45a.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d3or5d0jdz94or.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate |
| `ppurifier.game.xiaomi.com` | `xiaomi.com` | subdomain | adrules_china, anti_ad_china |
| `web-security-reports.services.atlassian.com` | `atlassian.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d383nfj8voyf25.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |

## family

- Candidates: 5994
- exact popular domain: 6
- subdomain of popular: 5988
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2757 |
| `amazonaws.com` | 1249 |
| `googleapis.com` | 500 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 143 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 71 |
| `fastly.net` | 65 |
| `mi.com` | 59 |
| `akamaized.net` | 44 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 41 |
| `tiktok.com` | 41 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 23 |
| `epicgames.com` | 20 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `dgisnfpt7brtf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d35his8u160id3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d31y97ze264gaa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1krvc3meyvigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rum.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2vptth0euqbxm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d7vpuvfe9qxyk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d3nj94pigtgs7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-cortex.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ddlh1467paih3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dvbee3zterhof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `amzn-lmerobrzvsd.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d1az618or4kzj8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3rjndf2qggsna.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `z55gxbf0bb.execute-api.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `dnk2wr2ch6zxa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `extranet.ap-southeast-1.miui-l7-feedback.qkou0akepj.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d1o0necvebhbfq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `iseller-app-logs.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `gtm.wise.com` | `wise.com` | subdomain | hagezi_pro_plus |
| `cg-extension.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_doh_vpn_bypass |
| `d2g8ksx1za632p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `attr-logs.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d31ykvhok3bnqh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `l4-metrics-agent-s0-7c551d28c9ca34fc.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `graph.instagram.com` | `instagram.com` | subdomain | hagezi_pro_plus |
| `dlrioxg1637dk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2483bverkkvsp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gtm.firefox.com` | `firefox.com` | subdomain | hagezi_pro_plus |
| `dwr3zytn850g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `collector-proxy-alb-2010247109.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2fw3s7rfepszt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6192061962-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |

## lite

- Candidates: 3221
- exact popular domain: 0
- subdomain of popular: 3221
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1989 |
| `amazonaws.com` | 590 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 47 |
| `mi.com` | 47 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `google.com` | 15 |
| `azure.com` | 14 |
| `fastly.net` | 14 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `linkedin.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dpirwgljl6cjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d28y0kgqlw9ulu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `3destate-analytics-prd-ggf0dthchue5c3b7.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d1856n6bep9gel.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `alb-matomo-vls-1559573071.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3t87ooo0697p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1zhmd1pxxxajf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d35his8u160id3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d31y97ze264gaa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `bigdata.ssp.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d2vptth0euqbxm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `amazon-adsystem.amazon.com` | `amazon.com` | subdomain | hagezi_normal |
| `insights-collector.newrelic.com` | `newrelic.com` | subdomain | hagezi_normal |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rtb-us-west.linkedin.com` | `linkedin.com` | subdomain | hagezi_normal |
| `d32z5ni8t5127x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d19oo8r6k9oumb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3nj94pigtgs7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ddlh1467paih3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d11hjbdxxtogg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1uc64ype5braa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3so0g2pxg0u5a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3pel2vlstnlu9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dvbee3zterhof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2jsvulelid3e4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mkttag.ebay.com` | `ebay.com` | subdomain | hagezi_normal |
| `t-antenna.asana.com` | `asana.com` | subdomain | hagezi_normal |
| `ams-pageview-public.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d18e74vjvmvza1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2t77mnxyo7adj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_normal |
| `ddmuiijrdvv0s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1az618or4kzj8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4556
- exact popular domain: 2
- subdomain of popular: 4554
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2141 |
| `amazonaws.com` | 1007 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 133 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `akamaized.net` | 43 |
| `tiktok.com` | 41 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 38 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 23 |
| `epicgames.com` | 20 |
| `fastly.net` | 20 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d1f5e6p0r74ryd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dpirwgljl6cjp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d28y0kgqlw9ulu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `3destate-analytics-prd-ggf0dthchue5c3b7.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d1856n6bep9gel.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `alb-matomo-vls-1559573071.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3t87ooo0697p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1zhmd1pxxxajf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2xtsxue1drcnw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d35his8u160id3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d31y97ze264gaa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1krvc3meyvigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `bigdata.ssp.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `rum.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2vptth0euqbxm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `amazon-adsystem.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `dzs55b7slwyx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `rtb-us-west.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `d32z5ni8t5127x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d19oo8r6k9oumb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dsh7ky7308k4b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3nj94pigtgs7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-cortex.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `client-event-reporter.twitch.tv` | `twitch.tv` | subdomain | hagezi_pro_plus |
| `rdr-nu1x2cr7-gustngale.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `ddlh1467paih3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d11hjbdxxtogg5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d235m8fpdlskx9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `banners.designashirt.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1uc64ype5braa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d34mus83rrufza.cloudfront.net` | `cloudfront.net` | subdomain | shadowwhisperer_malware |
| `d3so0g2pxg0u5a.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d33f51dyacx7bd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-new-analytics-asg-lb-1114140953.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-cortex.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3pel2vlstnlu9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dvbee3zterhof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1057
- exact popular domain: 0
- subdomain of popular: 1057
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 450 |
| `amazonaws.com` | 404 |
| `cloudfront.net` | 156 |
| `azurewebsites.net` | 18 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `azure.com` | 4 |
| `slack.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `amzn-lmerobrzvsd.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `z55gxbf0bb.execute-api.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `6192061962-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cae8pwvkdvz9lysyfx2j.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6762262463-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1kr8w38cdbpdl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1gzrl5jnna3yx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7393974552-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `09rzc45a.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `kp4q7-file-serve.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5214005440-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1182121720-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1e5t7h3ph1fpq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `1132837296-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6020071615-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `hu6u9v9t53nwsm55diz1.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6581959769-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1iz6lkxr9mblm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6762330791-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8971884997-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8942737822-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ec2-44-243-189-40.us-west-2.compute.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `5242911920-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `enbfxbx5o9aim6.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `rr1krqu3s10ip3vn.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `email-verlification-notice-129188-6f60cdda.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dpduserrecountry-qxcb6lbw-miq1nzgn.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `bucket-bmw8oi6rmcyo.s3.eu-central-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `8681983308-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `328591b8f8a84799a511ca989f0cef7a.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `qd26qurzoh1g.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `roundcubewebmailupgrade77435.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `rm01b4c6d3e8d4e2c8d1d2c.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `uhu1fecb.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `zaklkqsdiughwxcuiwiiuqsdqsd.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `izgse83lunqqeajesn8d.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dap2y8k6nefku.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `bokamalas.s3.eu-west-3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2bzw8l67tx95w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `public-resource-1762446289237946500.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6098
- exact popular domain: 2
- subdomain of popular: 6096
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2323 |
| `amazonaws.com` | 1647 |
| `googleapis.com` | 555 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 172 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 68 |
| `azure.com` | 68 |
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
| `epicgames.com` | 25 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gr.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d35his8u160id3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d31y97ze264gaa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1krvc3meyvigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rum.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2vptth0euqbxm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3nj94pigtgs7y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vn-adtech-prod-us-east-1-cortex.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ddlh1467paih3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `matomo-alb-mdbooking-prod-1710350398.il-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dvbee3zterhof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `amzn-lmerobrzvsd.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d1az618or4kzj8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3rjndf2qggsna.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dew9ckzjyt2gn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `z55gxbf0bb.execute-api.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `dzpcfnzjaq7lj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dnk2wr2ch6zxa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `extranet.ap-southeast-1.miui-l7-feedback.qkou0akepj.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `iseller-app-logs.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `gtm.wise.com` | `wise.com` | subdomain | hagezi_ultimate |
| `d2g8ksx1za632p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `attr-logs.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d5xsfddfzb99g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `l4-metrics-agent-s0-7c551d28c9ca34fc.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `graph.instagram.com` | `instagram.com` | subdomain | hagezi_ultimate |
| `dlrioxg1637dk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2483bverkkvsp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `gtm.firefox.com` | `firefox.com` | subdomain | hagezi_ultimate |
| `dwr3zytn850g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `collector-proxy-alb-2010247109.sa-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2fw3s7rfepszt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `6192061962-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `rum.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rddiagnostics-g-au-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `graph.whatsapp.com` | `whatsapp.com` | subdomain | hagezi_ultimate |
| `gtp-mktg.booking.com` | `booking.com` | subdomain | hagezi_ultimate |

