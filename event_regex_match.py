import re

def list_regex_match(haystack: str, series: list, category: str, rv: any):
    for needle, priority in series:
        if rv is not None and rv[2] >= priority:
            continue
        if re.search(needle.lower(), haystack.lower()): # is lower here fine?
            return [category, "Regex matched: " + needle, priority]
    return rv

def regex_match(event_str: str,
                tournament_str: str,
                ranked_series: list,
                unranked_series: list,
                online_series: list):
    rv = None
    rv = list_regex_match(event_str, online_series, "online", rv)
    rv = list_regex_match(tournament_str, online_series, "online", rv)
    rv = list_regex_match(event_str, ranked_series, "ranked", rv)
    rv = list_regex_match(tournament_str, ranked_series, "ranked", rv)
    rv = list_regex_match(event_str, unranked_series, "unranked", rv)
    rv = list_regex_match(tournament_str, unranked_series, "unranked", rv)
    if rv is None:
        return None
    else:
        return [rv[0], rv[1]]
    return rv