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

- Candidates: 3801
- exact popular domain: 2
- subdomain of popular: 3799
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1998 |
| `amazonaws.com` | 703 |
| `xiaomi.com` | 210 |
| `microsoft.com` | 98 |
| `live.com` | 86 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `amazon.com` | 36 |
| `apple.com` | 35 |
| `googleapis.com` | 35 |
| `google.com` | 29 |
| `akamaized.net` | 25 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `webanalytics-front-api-beyable-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1j6ynnkkyzn6b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1uw69x4c2zrim.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `diagnostics.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `ei.monday.com` | `monday.com` | subdomain | hagezi_pro |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3kuse4dk8esyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro, phishing_filter |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1ap9gbbf77h85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dfgftt4ecf1of.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `tvboss.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `apiproxy-log-nlb-0dbe90394fe752bf.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d37ax1qs52h69r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `metric.trello.com` | `trello.com` | subdomain | hagezi_pro |
| `gg.google.com` | `google.com` | subdomain | hagezi_pro |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ph-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2t47qpr8mdhkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `qr-r-c72786f9.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d2keqa7g0xnve6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `3rdupgrade.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d2g6dhcga4weul.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2lzu2a5ishr7o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dxprljqoay4rt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2byenqwec055q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dep-analytics-one-production-bc2f3a635b2ee456.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `apiproxy-logging-s1-4a8c8a852b854f84.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dl4d3y1ajyv3q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sca.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `analytics-ttp2.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d1mob6w0cdx3a7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2483bverkkvsp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `firebaselogging-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `mailmunch.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7816
- exact popular domain: 2
- subdomain of popular: 7814
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2622 |
| `amazonaws.com` | 1918 |
| `googleapis.com` | 568 |
| `xiaomi.com` | 272 |
| `azure.com` | 232 |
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
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d1j6ynnkkyzn6b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `perfopsrumapi.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `app-dimensiona.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `workspaces-client-logs-prod-fra.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dxprljqoay4rt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `clarity-ingest-eus-d-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `d1mob6w0cdx3a7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `lf0-ad-ba-private-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `t7.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `syndication.x.com` | `x.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `posthog.slack.com` | `slack.com` | subdomain | hagezi_ultimate |
| `cdn-aimi.akamaized.net` | `akamaized.net` | subdomain | onehosts_xtra |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1rsh847opos9y.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `test.ad.xiaomi.com` | `xiaomi.com` | subdomain | awavenue, steven_black |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d2m6mzhbzc72b5.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `adserver-clarium-446793891.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `locationhistoryaggregates-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d38b9p5p6tfonb.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `pagead.google.com` | `google.com` | subdomain | abpvn, adrules_china, anti_ad_china |
| `d5nxst8fruw4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra, steven_black, turkish_ad_hosts |
| `extranet.ap-southeast-1.miui-l7-feedback.s3hawgekth.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1hl7ya5ggieq0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `track-visit.monday.com` | `monday.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `seedapp-creative.s3.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, hagezi_ultimate, oisd_big, steven_black |
| `hk2sch130021518.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `d.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate, oisd_big |
| `powerpoint-logs-385759858167.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `advertising.staging.walmart.com` | `walmart.com` | subdomain | hagezi_ultimate |
| `d3rjsaqi5btg9e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d6l5p6w9iib9r.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, onehosts_xtra, shadowwhisperer_malware |
| `d2cmh8xu3ncrj2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_tif, hagezi_ultimate, oisd_big, shadowwhisperer_malware |
| `id.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `adserver-clarium-1718981494.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |

## family

- Candidates: 5889
- exact popular domain: 6
- subdomain of popular: 5883
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2738 |
| `amazonaws.com` | 1172 |
| `googleapis.com` | 496 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 136 |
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
| `reddit.com` | 26 |
| `epicgames.com` | 25 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1j6ynnkkyzn6b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1ap9gbbf77h85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2keqa7g0xnve6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dg0o85eobdnuh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `news-abroad.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `dxprljqoay4rt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `5213958333-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d1cu1v8rtmkdap.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `clarity-ingest-eus-d-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d1mob6w0cdx3a7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dqwow4xvbctco.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d1nmhytiylvrwa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `caidenhashuzz.global.ssl.fastly.net` | `fastly.net` | subdomain | hagezi_doh_vpn_bypass |
| `8992548939-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `images.frbusiness.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `lf0-ad-ba-private-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d1mib12jcgwmnv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `screenmonitor.s3.us-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `t7.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d21lp3bv4cvrq0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `8862512280-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `syndication.x.com` | `x.com` | subdomain | hagezi_pro_plus |
| `posthog.slack.com` | `slack.com` | subdomain | hagezi_pro_plus |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1rsh847opos9y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dm50eugvywuiu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `1250425534-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `test-permission-check-invalid-name-05b4b6e9.s3-website.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d1dbv7zooc4378.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2m6mzhbzc72b5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d38b9p5p6tfonb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2rsvcm1r8uvmf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3208
- exact popular domain: 0
- subdomain of popular: 3208
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1985 |
| `amazonaws.com` | 579 |
| `xiaomi.com` | 72 |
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
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `substack.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `webanalytics-front-api-beyable-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1j6ynnkkyzn6b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1uw69x4c2zrim.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `diagnostics.googleapis.com` | `googleapis.com` | subdomain | hagezi_normal |
| `ei.monday.com` | `monday.com` | subdomain | hagezi_normal |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3kuse4dk8esyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ap9gbbf77h85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dfgftt4ecf1of.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adobemetrics.okta.com` | `okta.com` | subdomain | hagezi_normal |
| `apiproxy-log-nlb-0dbe90394fe752bf.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d37ax1qs52h69r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `metric.trello.com` | `trello.com` | subdomain | hagezi_normal |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2t47qpr8mdhkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2keqa7g0xnve6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2g6dhcga4weul.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `target-us.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d2lzu2a5ishr7o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dxprljqoay4rt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2byenqwec055q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dep-analytics-one-production-bc2f3a635b2ee456.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `apiproxy-logging-s1-4a8c8a852b854f84.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dl4d3y1ajyv3q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `sca.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `analytics-ttp2.us.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d1mob6w0cdx3a7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2483bverkkvsp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mailmunch.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dh4694oqun6pp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-pod5-dvc-telemetry-podlbalb-1565820981.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1ftkft7iiluq6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1nmhytiylvrwa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d15skjf5hy9xr6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4472
- exact popular domain: 2
- subdomain of popular: 4470
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2127 |
| `amazonaws.com` | 940 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 128 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 50 |
| `akamaized.net` | 44 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 37 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `epicgames.com` | 25 |
| `reddit.com` | 25 |
| `fastly.net` | 21 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `webanalytics-front-api-beyable-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `d2o5idwacg3gyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1j6ynnkkyzn6b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1uw69x4c2zrim.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `diagnostics.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `ei.monday.com` | `monday.com` | subdomain | hagezi_pro_plus |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1180od816jent.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3kuse4dk8esyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, phishing_filter |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d1ap9gbbf77h85.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dfgftt4ecf1of.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `tvboss.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `apiproxy-log-nlb-0dbe90394fe752bf.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d37ax1qs52h69r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `metric.trello.com` | `trello.com` | subdomain | hagezi_pro_plus |
| `gg.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d1yh10k4hi0fgx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ph-miuilog.sms.intl.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d2t47qpr8mdhkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d4el4parm0zb3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `qr-r-c72786f9.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `d2keqa7g0xnve6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `eu-r-teams.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `3rdupgrade.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `visio-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `mpk-ads.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2g6dhcga4weul.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `news-abroad.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `adexchangebuyer.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `analytics-vipui-alb-659721234.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2lzu2a5ishr7o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3kyk5bao1crtw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dxprljqoay4rt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d2byenqwec055q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `dep-analytics-one-production-bc2f3a635b2ee456.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `apiproxy-logging-s1-4a8c8a852b854f84.elb.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `clarity-ingest-eus-d-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 2311
- exact popular domain: 0
- subdomain of popular: 2311
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1433 |
| `googleapis.com` | 446 |
| `amazonaws.com` | 385 |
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
| `sentry.io` | 1 |
| `spotify.com` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d145ghnzqbsasr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `app-dimensiona.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `dxprljqoay4rt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5213958333-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1mob6w0cdx3a7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8992548939-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8862512280-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1rsh847opos9y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dm50eugvywuiu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `1250425534-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `test-permission-check-invalid-name-05b4b6e9.s3-website.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2m6mzhbzc72b5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d38b9p5p6tfonb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1dd47djskh5y8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d2rsvcm1r8uvmf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dm62uysn32ppt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1hl7ya5ggieq0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `6762330791-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `unilayer4598.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d3rjsaqi5btg9e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d6l5p6w9iib9r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `settlingbucketconfiurationserviceprovider.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d2cmh8xu3ncrj2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dlmr7hpb2buud.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d2zafracf2u77q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1qow5kxfhwlu8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5213963877-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dwebwj8qthne8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d17c5vf4t6okfg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `5321141965-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d1boik8k1ctool.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d261u4g5nqprix.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d325d2mtoblkfq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |

## ultimate

- Candidates: 6155
- exact popular domain: 2
- subdomain of popular: 6153
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2434 |
| `amazonaws.com` | 1582 |
| `googleapis.com` | 552 |
| `xiaomi.com` | 209 |
| `azurewebsites.net` | 164 |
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
| `d31h09ditj91uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d1j6ynnkkyzn6b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d13j11nqjt0s84.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `perfopsrumapi.akamaized.net` | `akamaized.net` | subdomain | hagezi_ultimate |
| `app-dimensiona.s3.sa-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `workspaces-client-logs-prod-fra.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dxprljqoay4rt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `clarity-ingest-eus-d-sc.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate |
| `d1mob6w0cdx3a7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `lf0-ad-ba-private-sg.tiktok.com` | `tiktok.com` | subdomain | hagezi_ultimate |
| `t7.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `syndication.x.com` | `x.com` | subdomain | hagezi_ultimate |
| `posthog.slack.com` | `slack.com` | subdomain | hagezi_ultimate |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1rsh847opos9y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `performanceparameters.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d2m6mzhbzc72b5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d3ngt858zasqwf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `locationhistoryaggregates-pa.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d38b9p5p6tfonb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d5nxst8fruw4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `extranet.ap-southeast-1.miui-l7-feedback.s3hawgekth.elb.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `d1hl7ya5ggieq0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `track-visit.monday.com` | `monday.com` | subdomain | hagezi_ultimate |
| `seedapp-creative.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `powerpoint-logs-385759858167.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `advertising.staging.walmart.com` | `walmart.com` | subdomain | hagezi_ultimate |
| `d3rjsaqi5btg9e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d6l5p6w9iib9r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d2cmh8xu3ncrj2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `id.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `dlmr7hpb2buud.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |
| `d1miuq6afqay8u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `entrecard.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `tf-prod-ssgtm-container-1624717518.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2zafracf2u77q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1qow5kxfhwlu8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, hagezi_ultimate, shadowwhisperer_malware |

