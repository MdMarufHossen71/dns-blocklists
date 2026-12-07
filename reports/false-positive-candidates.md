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

- Candidates: 3621
- exact popular domain: 2
- subdomain of popular: 3619
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1999 |
| `amazonaws.com` | 562 |
| `xiaomi.com` | 209 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `mi.com` | 57 |
| `azurewebsites.net` | 51 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `apple.com` | 35 |
| `googleapis.com` | 35 |
| `amazon.com` | 32 |
| `google.com` | 29 |
| `linkedin.com` | 25 |
| `akamaized.net` | 24 |
| `reddit.com` | 21 |
| `fastly.net` | 15 |
| `azure.com` | 14 |
| `spotify.com` | 12 |
| `datadoghq.com` | 11 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `load.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2byenqwec055q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `a.union.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `extranet.ap-southeast-1.miui-l7-feedback.qkou0akepj.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d3ej838ds58re9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2lahoz916es9g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `apiproxy-log-nlb-72c5f7ae51b322e8.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `newkste05836.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `resources-real1df2382bbundle.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `ads.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d192r5l88wrng7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `demandmedia.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dvwztnx4ab3fl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `collector-cdn.github.com` | `github.com` | subdomain | hagezi_pro |
| `d2qqkq2ozhynzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `fr.feedback.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d3t16rotvvsanj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dg9sw33hxt5i7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qxd84135kurx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2zbpgxs57sg1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2qf34ln5axea0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adfair-analytics-alb-648754391.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2wu036mkcz52n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prod-metaflow-analytics-nlb-409cbb5bb51c9cc3.elb.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `tbiodpt0-spsksjd33.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d12e9f83wyj0ww.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_pro |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d35ve945gykp9v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rddiagnostics-g-au-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d34z52lz2jji1t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d830x8j3o1b2k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mailmunch.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1tprjo2w7krrh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dec-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7558
- exact popular domain: 2
- subdomain of popular: 7556
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2533 |
| `amazonaws.com` | 1793 |
| `googleapis.com` | 569 |
| `xiaomi.com` | 271 |
| `azure.com` | 228 |
| `microsoft.com` | 177 |
| `azurewebsites.net` | 175 |
| `windows.com` | 120 |
| `live.com` | 99 |
| `apple.com` | 97 |
| `akamaized.net` | 88 |
| `google.com` | 76 |
| `mi.com` | 71 |
| `amazon.com` | 67 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `load.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `8522399666-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newkste05836.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6852341108-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `sgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `prod-metaflow-analytics-nlb-409cbb5bb51c9cc3.elb.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tbiodpt0-spsksjd33.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `zrh21prdapp02-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `genesys.okta.com` | `okta.com` | subdomain | onehosts_xtra |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `omtr1.partners.salesforce.com` | `salesforce.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china |
| `ep7.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `fundingchoicesmessages.google.com` | `google.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black, turkish_ad_hosts |
| `p.twitter.com` | `twitter.com` | subdomain | adrules_china, anti_ad_china, onehosts_xtra |
| `content-analyticsreporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `hosts.prod-fn-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d2m54y8a2kdtj1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `webapk-cdn.internet.apps.samsung.com` | `samsung.com` | subdomain | onehosts_xtra |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `rum16.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `alb-vlyby-tracking-prebid-720843281.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `1133078510-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d21aw2xov4zz0i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3j8pfor58pj90.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adrules_china, hagezi_ultimate |
| `d26e5rmb2qzuo3.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | oisd_big, urlhaus |
| `d1ytalcrl612d7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `8131137229-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `gimp.zendesk.com` | `zendesk.com` | subdomain | adrules_china, oisd_big, scamblocklist |
| `a2-ws-analytics-pr.azurewebsites.net` | `azurewebsites.net` | subdomain | onehosts_xtra |
| `euc-onenote-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `d3rhktq8uy839j.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big |
| `d2vig74li2resi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, steven_black |
| `aeef1b033fe9c48ada6c559fb84854f1-86e0a8e50803f25c.elb.ap-northeast-2.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `ddtoaljk56iwc.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `d18yyyqht609b0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `stats.ebay.com` | `ebay.com` | subdomain | adguard_dns_filter |
| `cpq23prdapp02-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `d21icdv45rw4c3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d39hdzmeufnl50.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |

## family

- Candidates: 5733
- exact popular domain: 6
- subdomain of popular: 5727
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2732 |
| `amazonaws.com` | 1068 |
| `googleapis.com` | 496 |
| `xiaomi.com` | 208 |
| `azurewebsites.net` | 125 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `fastly.net` | 66 |
| `azure.com` | 64 |
| `mi.com` | 58 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `google.com` | 40 |
| `amazon.com` | 39 |
| `apple.com` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `epicgames.com` | 19 |
| `hubspot.com` | 16 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `load.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `telemetry.connect.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `extranet.ap-southeast-1.miui-l7-feedback.qkou0akepj.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `8522399666-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `newkste05836.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `6852341108-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `ads.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `sgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `doh-mullvad.quad9.net` | `quad9.net` | subdomain | hagezi_doh_vpn_bypass |
| `prod-metaflow-analytics-nlb-409cbb5bb51c9cc3.elb.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tbiodpt0-spsksjd33.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `email-verlification-notice-129233-7c0b1e80.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d34z52lz2jji1t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d830x8j3o1b2k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3gnlijgh4zcei.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `content-analyticsreporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `hosts.prod-fn-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d2m54y8a2kdtj1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `du4rq1xqh3i1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d17mftathjaa8l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d14p8nzdvd75ly.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prod-matomo-928752615.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dax3x3wqpt2q3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `7372235246-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `rum16.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `1133078510-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `tempo-client-metric-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ftghgf-name.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `waid-production-analytics-public-1489118097.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d37abonb6ucrhx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d21aw2xov4zz0i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d26e5rmb2qzuo3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `boredomss.a.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | urlhaus |
| `d1ytalcrl612d7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3003
- exact popular domain: 0
- subdomain of popular: 3003
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1985 |
| `amazonaws.com` | 450 |
| `xiaomi.com` | 64 |
| `samsung.com` | 40 |
| `azurewebsites.net` | 36 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `mi.com` | 32 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `akamaized.net` | 18 |
| `apple.com` | 18 |
| `amazon.com` | 14 |
| `fastly.net` | 14 |
| `google.com` | 14 |
| `azure.com` | 11 |
| `googleapis.com` | 9 |
| `substack.com` | 8 |
| `ebay.com` | 7 |
| `linkedin.com` | 7 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `load.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2byenqwec055q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3ej838ds58re9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2lahoz916es9g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `apiproxy-log-nlb-72c5f7ae51b322e8.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `newkste05836.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `ads.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d192r5l88wrng7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `demandmedia.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dvwztnx4ab3fl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `collector-cdn.github.com` | `github.com` | subdomain | hagezi_normal |
| `d2qqkq2ozhynzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3t16rotvvsanj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dg9sw33hxt5i7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qxd84135kurx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2zbpgxs57sg1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2qf34ln5axea0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adfair-analytics-alb-648754391.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2wu036mkcz52n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-metaflow-analytics-nlb-409cbb5bb51c9cc3.elb.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `mobile-collector-origin.newrelic.com` | `newrelic.com` | subdomain | hagezi_normal |
| `tbiodpt0-spsksjd33.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d12e9f83wyj0ww.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_normal |
| `d35ve945gykp9v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-au-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `d34z52lz2jji1t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d830x8j3o1b2k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1w24oanovvxvg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mailmunch.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1tprjo2w7krrh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dvqcs4w0eo35b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mobile-telemetry-1356052157.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `gtp-mktg.booking.com` | `booking.com` | subdomain | hagezi_normal |
| `d1mikxzr3lp4va.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1pwvobm9k031m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3vp85u5z4wlqf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `hosts.prod-fn-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d2m54y8a2kdtj1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4310
- exact popular domain: 2
- subdomain of popular: 4308
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2119 |
| `amazonaws.com` | 832 |
| `xiaomi.com` | 208 |
| `microsoft.com` | 121 |
| `azurewebsites.net` | 117 |
| `live.com` | 89 |
| `azure.com` | 61 |
| `mi.com` | 58 |
| `googleapis.com` | 49 |
| `akamaized.net` | 44 |
| `tiktok.com` | 42 |
| `amazon.com` | 38 |
| `apple.com` | 37 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `epicgames.com` | 19 |
| `hubspot.com` | 16 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `load.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2byenqwec055q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `a.union.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `telemetry.connect.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `extranet.ap-southeast-1.miui-l7-feedback.qkou0akepj.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d3ej838ds58re9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adx-vpc-winners-1339462696.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2lahoz916es9g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `apiproxy-log-nlb-72c5f7ae51b322e8.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `newkste05836.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `resources-real1df2382bbundle.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `ads.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d192r5l88wrng7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `demandmedia.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dvwztnx4ab3fl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `collector-cdn.github.com` | `github.com` | subdomain | hagezi_pro_plus |
| `d2qqkq2ozhynzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `fr.feedback.xmpush.global.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d3t16rotvvsanj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dg9sw33hxt5i7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3qxd84135kurx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2zbpgxs57sg1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2qf34ln5axea0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adfair-analytics-alb-648754391.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2wu036mkcz52n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mobirix-alb-245345665.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `prod-metaflow-analytics-nlb-409cbb5bb51c9cc3.elb.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `tbiodpt0-spsksjd33.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d12e9f83wyj0ww.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d3k7763f4wtqhq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d35ve945gykp9v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-au-r1.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d34z52lz2jji1t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d830x8j3o1b2k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1069
- exact popular domain: 0
- subdomain of popular: 1069
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 447 |
| `amazonaws.com` | 384 |
| `cloudfront.net` | 191 |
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
| `8522399666-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6852341108-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `email-verlification-notice-129233-7c0b1e80.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7372235246-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133078510-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3docvychcku54.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | urlhaus |
| `8131137229-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `gimp.zendesk.com` | `zendesk.com` | subdomain | scamblocklist |
| `1133112402-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9591910648-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1gzrl5jnna3yx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `storagealerts.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `lfxdlazjwlnex43uhh6b.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5711498416-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `zomato-data-lake.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `09rzc45a.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2khucrcrpjgvs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `uhu7e035.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `zqzhh6012ufngvf454st.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8131613138-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3j9d91vxmbmsx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `practicalpublishing.s3.dualstack.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `logserves.s3-accelerate.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1132945666-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6452558117-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6842441133-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ayccacy93qie7xe.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `microsoftsignin.azurewebsites.net` | `azurewebsites.net` | subdomain | phishing_army |
| `d3g4zswpacwtfb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, stalkerware |
| `8711700575-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7712781144-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `public-redirect-1774581129390500600.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2f4zpg1mgzwov.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1vh0xkmncek4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3i1asoswufp5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `66173681.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `brunoespiao2.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `8942736627-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5532353374-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 5836
- exact popular domain: 2
- subdomain of popular: 5834
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2334 |
| `amazonaws.com` | 1423 |
| `googleapis.com` | 553 |
| `xiaomi.com` | 208 |
| `azurewebsites.net` | 149 |
| `microsoft.com` | 96 |
| `live.com` | 93 |
| `apple.com` | 63 |
| `azure.com` | 61 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `amazon.com` | 45 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `reddit.com` | 26 |
| `hubspot.com` | 24 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `load.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `telemetry.connect.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `extranet.ap-southeast-1.miui-l7-feedback.qkou0akepj.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `8522399666-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `newkste05836.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6852341108-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ads.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `sgtus1-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `prod-metaflow-analytics-nlb-409cbb5bb51c9cc3.elb.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tbiodpt0-spsksjd33.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `static-doubleclick-net.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `tj1.stagingouter.pay.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `mx.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `ep7.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `email-verlification-notice-129233-7c0b1e80.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d34z52lz2jji1t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d830x8j3o1b2k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `fundingchoicesmessages.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `content-analyticsreporting.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `hosts.prod-fn-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d2m54y8a2kdtj1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `du4rq1xqh3i1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d14p8nzdvd75ly.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `prod-matomo-928752615.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dax3x3wqpt2q3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `edge-log-gateway-web-2f8111e8e5387748.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3i28n8laz9lyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `7372235246-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `rum16.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `alb-vlyby-tracking-prebid-720843281.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `1133078510-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `tempo-client-metric-prod.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `waid-production-analytics-public-1489118097.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d37abonb6ucrhx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d21aw2xov4zz0i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3j8pfor58pj90.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d26e5rmb2qzuo3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3docvychcku54.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | urlhaus |
| `d1ytalcrl612d7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

