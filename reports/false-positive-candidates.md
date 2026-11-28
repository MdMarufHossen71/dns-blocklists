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

- Candidates: 3863
- exact popular domain: 2
- subdomain of popular: 3861
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2002 |
| `amazonaws.com` | 742 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 86 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `akamaized.net` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `amazon.com` | 36 |
| `apple.com` | 35 |
| `googleapis.com` | 35 |
| `google.com` | 29 |
| `linkedin.com` | 26 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 17 |
| `datadoghq.com` | 12 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3cesrg5igdcgt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dppaivsn6f9dy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `rddiagnostics-g-apac-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `sessions-bugsnag.docker.com` | `docker.com` | subdomain | hagezi_pro |
| `dnn4px252i5wx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qxwzhswv93jk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3yl7tmbqe1mq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2gvl5uc8ok149.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro, phishing_filter |
| `d1hogxc58mhzo9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3vk40ihlliju7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2it5qvo5v7f26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `gg.google.com` | `google.com` | subdomain | hagezi_pro |
| `migc.g.mi.com` | `mi.com` | subdomain | hagezi_pro |
| `d38psrni17bvxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sentry-script.s3.ap-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dzdgfp673c1p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro |
| `d10psrq44igbex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2km1jjvhgh7xw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `37be4d7f4c7b5e.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `epnt.ebay.com` | `ebay.com` | subdomain | hagezi_pro |
| `duiwcg72w56ze.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pgtus6-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2pt12ct4kmq21.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d17tqr44y57o31.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `metrics.us-vaameti1.e30.prod.infra.webex.com` | `webex.com` | subdomain | hagezi_pro |
| `analytics.google.com` | `google.com` | subdomain | hagezi_pro |
| `pf.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d3v3bqdndm4erx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d30s0lx1onfwyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `line.ad-seek.biz.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1lo4oi08ke2ex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `cac-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7739
- exact popular domain: 2
- subdomain of popular: 7737
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2567 |
| `amazonaws.com` | 1896 |
| `googleapis.com` | 566 |
| `xiaomi.com` | 272 |
| `azure.com` | 233 |
| `azurewebsites.net` | 188 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 100 |
| `live.com` | 97 |
| `akamaized.net` | 89 |
| `google.com` | 77 |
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
| `d2km1jjvhgh7xw.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `7972023707-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2badvwg0mti9p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `glucopril.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `analytics.google.com` | `google.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, peter_lowe, steven_black, turk_adlist, turkish_ad_hosts |
| `tec-prd-usvga-93190-rwd-logs-01.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5222739889-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2pa5pbpozeh1f.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1ce7ar9ygqaw4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `beehiiv-adnetwork-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dmw2pzbenclyd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `duh0b8nl8uhfn.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d17ebhrlbr4s4.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `rtb-vto.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `ddvbjehruuj5y.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `w35-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |
| `mis.g.mi.com` | `mi.com` | subdomain | hagezi_ultimate, oisd_big |
| `iafrikan-banner-ad.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `web-fallback.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `6912535722-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1lihuem8ojqxz.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `global-check-itbusiness.azurewebsites.net` | `azurewebsites.net` | subdomain | oisd_big, onehosts_xtra |
| `gvx01prdapp02-canary-opaph.netmon.azure.com` | `azure.com` | subdomain | onehosts_xtra |
| `affiliate.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `segment.digitalocean.com` | `digitalocean.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `gh-prod-umami-grubhub.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d24yj1kykxwq2x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `a50.g2.akamai.net` | `akamai.net` | subdomain | oisd_big, onehosts_xtra, steven_black |
| `d2t1li5434uzqm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `ads-cogocast-net-1727671867.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6751764238-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1n3tk65esqc4k.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `bee-apps.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, hagezi_ultimate |
| `d21y75miwcfqoq.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d32ajg1ye8vnl9.cloudfront.net` | `cloudfront.net` | subdomain | adrules_china, hagezi_ultimate, steven_black |
| `auc-visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dne6rbzy5csnc.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |

## family

- Candidates: 5923
- exact popular domain: 6
- subdomain of popular: 5917
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2736 |
| `amazonaws.com` | 1208 |
| `googleapis.com` | 494 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 137 |
| `microsoft.com` | 121 |
| `live.com` | 87 |
| `azure.com` | 69 |
| `fastly.net` | 67 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `google.com` | 42 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 39 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `epicgames.com` | 21 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dppaivsn6f9dy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3vk40ihlliju7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3vxb7dmujve5i.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1f5l0xcz58mrs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d10psrq44igbex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2km1jjvhgh7xw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `37be4d7f4c7b5e.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3jb1hiazbhf2r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `7972023707-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `acceleratisnot-gay.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mpk-ads.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3esc8t0xvf1p8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1f3mxcdh9d9m9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `email-verlification-notice-129196-8db9565a.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `glucopril.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1gx3j8kwj94us.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `analytics.google.com` | `google.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `d3v3bqdndm4erx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `5222739889-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `8131137229-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dgsczf0qc6fw8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `beehiiv-adnetwork-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dmw2pzbenclyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `duh0b8nl8uhfn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2p3h6fha0qln0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `speee-ad.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `ddvbjehruuj5y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `w35-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `mis.g.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d311dco7myupmk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `rum.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `cdj-dap.s3-ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `iafrikan-banner-ad.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `analytics.store-jp.nintendo.com` | `nintendo.com` | subdomain | hagezi_pro_plus |
| `d38optp29wd03m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3236
- exact popular domain: 0
- subdomain of popular: 3236
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1983 |
| `amazonaws.com` | 587 |
| `xiaomi.com` | 71 |
| `mi.com` | 49 |
| `azurewebsites.net` | 46 |
| `samsung.com` | 40 |
| `microsoft.com` | 39 |
| `tiktok.com` | 36 |
| `akamaized.net` | 30 |
| `newrelic.com` | 20 |
| `apple.com` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `google.com` | 14 |
| `datadoghq.com` | 9 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3cesrg5igdcgt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dppaivsn6f9dy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `rddiagnostics-g-apac-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `dnn4px252i5wx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qxwzhswv93jk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3yl7tmbqe1mq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2gvl5uc8ok149.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1hogxc58mhzo9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3vk40ihlliju7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2it5qvo5v7f26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d38psrni17bvxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dzdgfp673c1p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_normal |
| `d10psrq44igbex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2km1jjvhgh7xw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `epnt.ebay.com` | `ebay.com` | subdomain | hagezi_normal |
| `duiwcg72w56ze.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2pt12ct4kmq21.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d17tqr44y57o31.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `metrics.us-vaameti1.e30.prod.infra.webex.com` | `webex.com` | subdomain | hagezi_normal |
| `analytics.google.com` | `google.com` | subdomain | hagezi_normal |
| `d3v3bqdndm4erx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d30s0lx1onfwyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `line.ad-seek.biz.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1lo4oi08ke2ex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3td6g0k30g56f.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d4ebx5h0p80bx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `umami-imagehotelphoto.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `beehiiv-adnetwork-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dmw2pzbenclyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3aa0ztdn3oibi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1n00d49gkbray.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3mqyj199tigh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4516
- exact popular domain: 2
- subdomain of popular: 4514
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2124 |
| `amazonaws.com` | 987 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 127 |
| `microsoft.com` | 120 |
| `live.com` | 87 |
| `azure.com` | 66 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `google.com` | 39 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `fastly.net` | 22 |
| `epicgames.com` | 21 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3cesrg5igdcgt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dppaivsn6f9dy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `rddiagnostics-g-apac-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `sessions-bugsnag.docker.com` | `docker.com` | subdomain | hagezi_pro_plus |
| `dnn4px252i5wx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2d8qsxiai9qwj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3qxwzhswv93jk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3yl7tmbqe1mq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2gvl5uc8ok149.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, phishing_filter |
| `d1hogxc58mhzo9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3vk40ihlliju7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2it5qvo5v7f26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `gg.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `migc.g.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d38psrni17bvxu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sentry-script.s3.ap-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dzdgfp673c1p0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `7q1z79gxsi.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_pro_plus |
| `trendmd.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `corporateforms.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_pro_plus |
| `d10psrq44igbex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2km1jjvhgh7xw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `37be4d7f4c7b5e.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2i4wzwe8j1np9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `gtm-tagging-vw-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `epnt.ebay.com` | `ebay.com` | subdomain | hagezi_pro_plus |
| `duiwcg72w56ze.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pgtus6-powerpoint-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `usheru-tracking-prod-lb-1842929218.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mpk-ads.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2pt12ct4kmq21.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d17tqr44y57o31.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d1m6l9dfulcyw7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.us-vaameti1.e30.prod.infra.webex.com` | `webex.com` | subdomain | hagezi_pro_plus |
| `analytics.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `pf.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2246
- exact popular domain: 0
- subdomain of popular: 2246
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1391 |
| `googleapis.com` | 444 |
| `amazonaws.com` | 359 |
| `azurewebsites.net` | 19 |
| `substack.com` | 8 |
| `slack.com` | 5 |
| `zendesk.com` | 5 |
| `azure.com` | 4 |
| `okta.com` | 2 |
| `tumblr.com` | 2 |
| `akamaized.net` | 1 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `google.com` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |
| `spotify.com` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dppaivsn6f9dy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3i53jfp87yx6w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d10psrq44igbex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2km1jjvhgh7xw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `37be4d7f4c7b5e.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `7972023707-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `email-verlification-notice-129196-8db9565a.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `glucopril.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3v3bqdndm4erx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5222739889-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8131137229-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ddvbjehruuj5y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2dqyloxalsakb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6912535722-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1133112402-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d7tst6bnt99p2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1lihuem8ojqxz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `deisd5o6v8rgq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6751764238-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1n3tk65esqc4k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `bee-apps.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dw55pg05c2rl5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dne6rbzy5csnc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dlne6myudrxi1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1zhmd1pxxxajf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dgaf2ncy4dtan.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6881221536-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1giy2e8l7jl1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dvv009j588zal.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8133787747-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1132038135-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `roundcubecpanelsericebucketamazonconfiguration.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `coursera-assessments.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `dtmm9h2satghl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `newksted75f1.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5273128026-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2ga0x5nt7ml6e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |

## ultimate

- Candidates: 6077
- exact popular domain: 2
- subdomain of popular: 6075
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2377 |
| `amazonaws.com` | 1563 |
| `googleapis.com` | 550 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 164 |
| `microsoft.com` | 97 |
| `live.com` | 91 |
| `apple.com` | 66 |
| `azure.com` | 66 |
| `mi.com` | 60 |
| `akamaized.net` | 58 |
| `google.com` | 50 |
| `amazon.com` | 47 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 22 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `dppaivsn6f9dy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d3vk40ihlliju7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3i53jfp87yx6w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d10psrq44igbex.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d2km1jjvhgh7xw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `37be4d7f4c7b5e.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `d1n3aexzs37q4s.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `7972023707-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2badvwg0mti9p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d39iocnrk5rxnb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `mpk-ads.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `email-verlification-notice-129196-8db9565a.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `glucopril.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `analytics.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `tec-prd-usvga-93190-rwd-logs-01.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d3v3bqdndm4erx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `5222739889-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `vmc-logs-irl-prod.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `1133104437-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8131137229-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cloudfront-access-logs-484907500245.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1ce7ar9ygqaw4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `beehiiv-adnetwork-production.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dmw2pzbenclyd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `duh0b8nl8uhfn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `speee-ad.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `rtb-vto.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `ddvbjehruuj5y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `w35-reporting-nel.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |
| `mis.g.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `rum.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `cdj-dap.s3-ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `iafrikan-banner-ad.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `analytics.store-jp.nintendo.com` | `nintendo.com` | subdomain | hagezi_ultimate |
| `d2dqyloxalsakb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `web-fallback.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `server-side-tagging-alb-1532029273.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `business-monitor-production.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d14bvk55lekxdw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |

