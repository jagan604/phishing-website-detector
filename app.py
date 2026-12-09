def extract_features(url):
    f = []
    f.append(-1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 1)  # UsingIP
    f.append(-1 if len(url) > 75 else 1)  # LongURL
    f.append(1)  # ShortURL
    f.append(-1 if '@' in url else 1)  # Symbol@
    f.append(-1 if url.count('//') > 1 else 1)  # Redirecting
    f.append(-1 if '-' in url else 1)  # PrefixSuffix-
    f.append(-1 if url.count('.') > 3 else 1)  # SubDomains
    f.append(1 if 'https' in url else -1)  # HTTPS
    f.append(1)  # DomainRegLen
    f.append(1)  # Favicon
    f.append(1)  # NonStdPort
    f.append(1)  # HTTPSDomainURL
    f.append(1)  # RequestURL
    f.append(1)  # AnchorURL
    f.append(1)  # LinksInScriptTags
    f.append(1)  # ServerFormHandler
    f.append(1)  # InfoEmail
    f.append(1)  # AbnormalURL
    f.append(1)  # WebsiteForwarding
    f.append(1)  # StatusBarCust
    f.append(1)  # DisableRightClick
    f.append(1)  # UsingPopupWindow
    f.append(1)  # IframeRedirection
    f.append(1)  # AgeofDomain
    f.append(1)  # DNSRecording
    f.append(1)  # WebsiteTraffic
    f.append(1)  # PageRank
    f.append(1)  # GoogleIndex
    f.append(1)  # LinksPointingToPage
    f.append(1)  # StatsReport
    return [f]
