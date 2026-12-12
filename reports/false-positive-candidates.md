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

- Candidates: 3774
- exact popular domain: 2
- subdomain of popular: 3772
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2000 |
| `amazonaws.com` | 702 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 63 |
| `mi.com` | 57 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 37 |
| `googleapis.com` | 35 |
| `amazon.com` | 34 |
| `google.com` | 29 |
| `akamaized.net` | 25 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 18 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `datadoghq.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2dq2ahtl5zl1z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | phishing_filter |
| `d1juimniehopp3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2f9q8zryik75d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `keha-matomo-tmt-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `server-108-138-199-94.mxp64.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d8c5y8fq3znwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2t72ftdissnrr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2camyomzxmxme.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `observe.gitlab.com` | `gitlab.com` | subdomain | hagezi_pro |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d318g7p3azvr44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `vn-adtech-beta-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `ppc-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `d3apzcqz3ghyay.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d26exkfgvy72ja.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `lms.roblox.com` | `roblox.com` | subdomain | hagezi_pro |
| `dil4q0t0blrf8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `data-lake-api.internet.apps.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `duu8lzqdm8tsz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d5nxst8fruw4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `tracking.opencandy.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2qn0djb6oujlt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads-api.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro |
| `d15bcy38hlba76.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `telemetry.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro |
| `altura-advertising.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `rddiagnostics-g-us-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `webtracking-azfun-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `d1diqetif5itzx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dh7lqnms5dfd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `engine-data.services.api.unity.com` | `unity.com` | subdomain | hagezi_pro |
| `d2ele6m9umnaue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `w39-reporting-csp.reddit.com` | `reddit.com` | subdomain | hagezi_pro |
| `pixel.reddit.com` | `reddit.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7609
- exact popular domain: 2
- subdomain of popular: 7607
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2523 |
| `amazonaws.com` | 1848 |
| `googleapis.com` | 571 |
| `xiaomi.com` | 240 |
| `azure.com` | 232 |
| `azurewebsites.net` | 189 |
| `microsoft.com` | 177 |
| `windows.com` | 120 |
| `apple.com` | 99 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `amazon.com` | 71 |
| `mi.com` | 71 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `crl.microsoft.com` | `microsoft.com` | subdomain | anti_ad_china |
| `apple-resources.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ads.youtube.com` | `youtube.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, awavenue, hagezi_ultimate, oisd_big, onehosts_xtra, peter_lowe, steven_black, turk_adlist, turkish_ad_hosts |
| `lms.roblox.com` | `roblox.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1lpgznae1530s.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `rddiagnostics-g-us-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `logs-wocamkvs5mp-eu-prod.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d19a04d0igndnt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `event.whatsapp.com` | `whatsapp.com` | subdomain | hagezi_ultimate |
| `6112358632-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3gzvoml0v92ql.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `settingsbucket.s3.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big |
| `ad-report-587501361.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dnn4px252i5wx.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `lynx-prod-beacon-alb-498367235.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `previewdocs061026000sharedcscloud.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `silverbullet-external-ats.itunes.apple.com` | `apple.com` | subdomain | onehosts_xtra |
| `analytics.facebook.com` | `facebook.com` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, turkish_ad_hosts |
| `8133787747-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `zqzhh6012ufngvf454st.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d1yz9u4jf6oqub.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ads.pinterest.com` | `pinterest.com` | subdomain | abpvn, adrules_china, anti_ad_china, awavenue, hagezi_ultimate, oisd_big, onehosts_xtra, peter_lowe, steven_black, turkish_ad_hosts |
| `d32yelvf3fh72e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, onehosts_xtra, phishing_army, phishing_filter |
| `kia-almotores.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `backstory.ebay.com` | `ebay.com` | subdomain | onehosts_xtra, turkish_ad_hosts |
| `amzn-s3-krlubvkjdfrsd.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army, steven_black |
| `mid4.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d39ion77s0ucuz.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `adsk-pnxproxy-prd-1753980530.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra, steven_black |
| `swiftrecruiters.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `us.tv.global.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d1wfhywg7qee26.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `us-east-1.dc.ads.linkedin.com` | `linkedin.com` | subdomain | steven_black |
| `ceratizit-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `dxzc1o98vrjl6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `beaconserver-ce-vpc0-1909323404.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |

## family

- Candidates: 5850
- exact popular domain: 6
- subdomain of popular: 5844
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2726 |
| `amazonaws.com` | 1175 |
| `googleapis.com` | 498 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 140 |
| `microsoft.com` | 122 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 65 |
| `mi.com` | 58 |
| `akamaized.net` | 46 |
| `tiktok.com` | 42 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 40 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `epicgames.com` | 18 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `apple-resources.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `d16o92476i642c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `lms.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `d5nxst8fruw4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `in.applicationinsights.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `telemetry.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `altura-advertising.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `rddiagnostics-g-us-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `engine-data.services.api.unity.com` | `unity.com` | subdomain | hagezi_pro_plus |
| `segment.digitalocean.com` | `digitalocean.com` | subdomain | hagezi_pro_plus |
| `d19a04d0igndnt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6112358632-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d3gzvoml0v92ql.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dgrkrt.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1su7676ffyt2e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8272171760-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `ad-report-587501361.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dqwow4xvbctco.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `dnn4px252i5wx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dba9ytko5p72r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `lynx-prod-beacon-alb-498367235.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1af165twk0zgn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `previewdocs061026000sharedcscloud.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `analytics.facebook.com` | `facebook.com` | subdomain | hagezi_pro_plus |
| `d2h69mua84zahq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `8133787747-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1g145x70srn7h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2h85i07ehs6ej.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `zqzhh6012ufngvf454st.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d1yz9u4jf6oqub.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `d2r65m10u0qqop.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d32yelvf3fh72e.cloudfront.net` | `cloudfront.net` | subdomain | phishing_army, phishing_filter |
| `6751304749-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d16hi2v1mh7lg7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3207
- exact popular domain: 0
- subdomain of popular: 3207
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1984 |
| `amazonaws.com` | 583 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 48 |
| `mi.com` | 46 |
| `samsung.com` | 40 |
| `tiktok.com` | 36 |
| `microsoft.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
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
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2dq2ahtl5zl1z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1juimniehopp3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2f9q8zryik75d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `keha-matomo-tmt-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d8c5y8fq3znwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2t72ftdissnrr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2camyomzxmxme.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d318g7p3azvr44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `vn-adtech-beta-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d3apzcqz3ghyay.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d26exkfgvy72ja.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `lms.roblox.com` | `roblox.com` | subdomain | hagezi_normal |
| `dil4q0t0blrf8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `data-lake-api.internet.apps.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `duu8lzqdm8tsz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d5nxst8fruw4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `tracking.opencandy.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2qn0djb6oujlt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-api.tiktok.com` | `tiktok.com` | subdomain | hagezi_normal |
| `d15bcy38hlba76.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `telemetry.googleapis.com` | `googleapis.com` | subdomain | hagezi_normal |
| `altura-advertising.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `rddiagnostics-g-us-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `webtracking-azfun-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `d1diqetif5itzx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dh7lqnms5dfd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `engine-data.services.api.unity.com` | `unity.com` | subdomain | hagezi_normal |
| `d2ele6m9umnaue.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `w39-reporting-csp.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `pixel.reddit.com` | `reddit.com` | subdomain | hagezi_normal |
| `dfidhqoaunepq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qrbrazsnzdog.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1i4rchxg0yau7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prod-eu-theymes-collector-collectorfilesv2bucket56-s1xrrtxnrbec.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4422
- exact popular domain: 2
- subdomain of popular: 4420
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2113 |
| `amazonaws.com` | 938 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 132 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 58 |
| `googleapis.com` | 48 |
| `akamaized.net` | 45 |
| `tiktok.com` | 42 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 37 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 24 |
| `fastly.net` | 20 |
| `epicgames.com` | 18 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2dq2ahtl5zl1z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `parceldayr.tumblr.com` | `tumblr.com` | subdomain | phishing_filter |
| `d1juimniehopp3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `eu-r-teams.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2f9q8zryik75d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `keha-matomo-tmt-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `server-108-138-199-94.mxp64.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d8c5y8fq3znwi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2t72ftdissnrr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `saphi-ads-images.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2camyomzxmxme.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `apple-resources.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `observe.gitlab.com` | `gitlab.com` | subdomain | hagezi_pro_plus |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-ad-quality.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2db10c4rkv9vb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d318g7p3azvr44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2q52i8yx3j68p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vn-adtech-beta-us-east-1-deployment.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ppc-excel-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d3apzcqz3ghyay.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d26exkfgvy72ja.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `lms.roblox.com` | `roblox.com` | subdomain | hagezi_pro_plus |
| `dil4q0t0blrf8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `data-lake-api.internet.apps.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `sentry-relay-prod-494163447.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `duu8lzqdm8tsz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d5nxst8fruw4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1r08wok4169a5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `in.applicationinsights.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `tracking.opencandy.com.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `conf-sg-dc.heytapdl.com.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `eu-r-office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2qn0djb6oujlt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-api.tiktok.com` | `tiktok.com` | subdomain | hagezi_pro_plus |
| `d15bcy38hlba76.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `staging-vivid-data-egress-adwords.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `telemetry.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1055
- exact popular domain: 0
- subdomain of popular: 1055
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `googleapis.com` | 450 |
| `amazonaws.com` | 380 |
| `cloudfront.net` | 179 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3ffyh413adywz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6112358632-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8272171760-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2lwxqei0cv44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `previewdocs061026000sharedcscloud.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dv2m1uumnsgtu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8133787747-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `zqzhh6012ufngvf454st.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d32yelvf3fh72e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `6751304749-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `kia-almotores.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `amzn-s3-krlubvkjdfrsd.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `swiftrecruiters.slack.com` | `slack.com` | subdomain | hagezi_tif |
| `d2y8g1hhn4k7zr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6371975006-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8942737822-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9282005414-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d2fmogbhn5i8qg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `dztww0ddy4n2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `beansdeals-static.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d373n2hi69hqg3.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_tif |
| `y5e4qtq-r1kj6sd84u1f.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8821979963-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `verification-810114-c8de270e.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `7393438428-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d27zo25ndi7m0e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `v4vw4ytvo4.execute-api.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `xrglinz4xix3dtys96z6.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `8131137229-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5223289394-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `drqizq79acwb026xmwjv.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5222988598-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9452179284-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8792504937-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5214054059-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3s44k86ttheoh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `s3amq.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6821719103-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5521648284-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `book4timepublic.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |

## ultimate

- Candidates: 5926
- exact popular domain: 2
- subdomain of popular: 5924
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2316 |
| `amazonaws.com` | 1511 |
| `googleapis.com` | 555 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 167 |
| `microsoft.com` | 96 |
| `live.com` | 93 |
| `apple.com` | 65 |
| `azure.com` | 65 |
| `mi.com` | 60 |
| `akamaized.net` | 59 |
| `amazon.com` | 48 |
| `google.com` | 48 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `hubspot.com` | 26 |
| `fastly.net` | 25 |
| `reddit.com` | 25 |
| `facebook.com` | 21 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2x19ia47o8gwm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2rjkjoraddx2p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `apple-resources.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ads.youtube.com` | `youtube.com` | subdomain | hagezi_ultimate |
| `d38mb48fqb1uza.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `lms.roblox.com` | `roblox.com` | subdomain | hagezi_ultimate |
| `d5nxst8fruw4z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3ffyh413adywz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `telemetry.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `altura-advertising.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `rddiagnostics-g-us-r0.wvd.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `logs-wocamkvs5mp-eu-prod.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `engine-data.services.api.unity.com` | `unity.com` | subdomain | hagezi_ultimate |
| `segment.digitalocean.com` | `digitalocean.com` | subdomain | hagezi_ultimate |
| `d19a04d0igndnt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `event.whatsapp.com` | `whatsapp.com` | subdomain | hagezi_ultimate |
| `6112358632-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3gzvoml0v92ql.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dgrkrt.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1su7676ffyt2e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8272171760-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `ad-report-587501361.us-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2lwxqei0cv44.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dnn4px252i5wx.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2n2qdkjbbe2l7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `lynx-prod-beacon-alb-498367235.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dba9ytko5p72r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1af165twk0zgn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `previewdocs061026000sharedcscloud.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `analytics.facebook.com` | `facebook.com` | subdomain | hagezi_ultimate |
| `dv2m1uumnsgtu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8133787747-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d21rpkgy8pahcu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1g145x70srn7h.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2h85i07ehs6ej.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `zqzhh6012ufngvf454st.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1yz9u4jf6oqub.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ads.pinterest.com` | `pinterest.com` | subdomain | hagezi_ultimate |
| `d32yelvf3fh72e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |

