#!/usr/bin/env python3
"""Test LogParser edge cases."""

import locale

import pytest

from parser201.classes import FMT
from parser201.classes import TZ
from parser201.classes import LogParser


def test_non_str():
    """Test inputs that are non-strings."""
    lp = LogParser(42)
    test_result = lp.ipaddress
    benchmark = None
    assert test_result == benchmark


def test_mangled_field1():
    """Test malformed input.

    Checks to see if a line containing mangled input can be recognized.
    In this case, I removed the space between userid and user name, so
    it becomes '--' instead of '- -'
    """
    logline = '198.0.200.105 -- [14/Jan/2014:09:36:50 -0800] "GET /svds.com/ '
    logline += 'rockandroll HTTP/1.1" 301 241 "-" "Mozilla/5.0 (Macintosh; '
    logline += "Intel Mac OS X 10_9_1) AppleWebKit/537.36 (KHTML, like Gecko) "
    logline += 'Chrome/ 31.0.1650.63 Safari/537.36"'
    lp = LogParser(logline)
    test_result = lp.ipaddress
    benchmark = None
    assert test_result == benchmark


def test_mangled_field2():
    """Test malformed input.

    Checks to see if a line containing mangled input can be recognized.
    In this case, I removed a quote mark from the beginning of the
    request line.
    """
    logline = "198.0.200.105 -- [14/Jan/2014:09:36:50 -0800] GET /svds.com/ "
    logline += 'rockandroll HTTP/1.1" 301 241 "-" "Mozilla/5.0 (Macintosh; '
    logline += "Intel Mac OS X 10_9_1) AppleWebKit/537.36 (KHTML, like Gecko) "
    logline += 'Chrome/ 31.0.1650.63 Safari/537.36"'
    lp = LogParser(logline)
    test_result = lp.ipaddress
    benchmark = None
    assert test_result == benchmark


@pytest.mark.parametrize("locales", [("C",), ("fr_FR.UTF-8", "French_France.1252")])
def test_apache_months(locales):
    """Read English months and render the month after UTC conversion."""
    line = '192.0.2.1 - - [01/mAr/2024:00:15:00 +0100] "GET / HTTP/1.1" 200 42 "-" "Example"'
    original = locale.setlocale(locale.LC_TIME)
    try:
        for name in locales:
            try:
                locale.setlocale(locale.LC_TIME, name)
                break
            except locale.Error:
                continue
        else:
            pytest.skip("French time locale unavailable")

        entry = LogParser(line)
        assert entry.ipaddress == "192.0.2.1"
        assert entry.timestamp == "01/Mar/2024:00:15:00 +0100"
        utc = LogParser(line, timezone=TZ.utc)
        assert utc.timestamp == "29/Feb/2024:23:15:00 +0000"
        date = LogParser(line, timezone=TZ.utc, dts_format=FMT.date_obj)
        assert date.timestamp.isoformat() == "2024-02-29T23:15:00+00:00"
    finally:
        locale.setlocale(locale.LC_TIME, original)


@pytest.mark.parametrize("day", ["01/Xxx/2024", "31/Feb/2024", "2024-03-01"])
def test_invalid_apache_date(day):
    """Reject unknown months, impossible dates and missing separators."""
    line = f'192.0.2.1 - - [{day}:00:15:00 +0100] "GET / HTTP/1.1" 200 42 "-" "Example"'
    assert LogParser(line).ipaddress is None


def test_useragent_escaped_quotes():
    """Keep the complete User-Agent, including its original escapes."""
    agent = r"Example/1.0 (\"beta\") Extra/2.0"
    logline = "192.0.2.1 - - [14/Jan/2014:09:36:50 -0800] "
    logline += f'"GET / HTTP/1.1" 200 42 "-" "{agent}"'
    assert LogParser(logline).useragent == agent


def test_useragent_escaped_backslash():
    """An escaped backslash must not consume the closing quote."""
    agent = r"Example/1.0\\"
    logline = "192.0.2.1 - - [14/Jan/2014:09:36:50 -0800] "
    logline += f'"GET / HTTP/1.1" 200 42 "-" "{agent}"'
    assert LogParser(logline).useragent == agent


def test_assign_ip():
    """Test assignment of an ipaddress."""
    lp = LogParser(42)
    lp.ipaddress = "192.168.1.1"
    assert lp.ipaddress == "192.168.1.1"


def test_assign_uid():
    """Test assignment of a userid."""
    lp = LogParser(42)
    lp.userid = "user@test.com"
    assert lp.userid == "user@test.com"


def test_assign_uname():
    """Test assignment of a username."""
    lp = LogParser(42)
    lp.username = "StarLord"
    assert lp.username == "StarLord"


def test_assign_tstamp():
    """Test assignment of a timestamp."""
    lp = LogParser(42)
    lp.timestamp = "24/Mar/2009:18:07:16 +0100"
    assert lp.timestamp == "24/Mar/2009:18:07:16 +0100"


def test_assign_req_line():
    """Test assignment of a request line."""
    lp = LogParser(42)
    lp.requestline = "GET /images/puce.gif HTTP/1.1"
    assert lp.requestline == "GET /images/puce.gif HTTP/1.1"


def test_assign_stat_code():
    """Test assignment of a status code."""
    lp = LogParser(42)
    lp.statuscode = 42
    assert lp.statuscode == 42


def test_assign_data_size():
    """Test assignment of a datasize field."""
    lp = LogParser(42)
    lp.datasize = 42
    assert lp.datasize == 42


def test_assign_referrer():
    """Test assignment of a referrer."""
    lp = LogParser(42)
    lp.referrer = "-"
    assert lp.referrer == "-"


def test_assign_uagent():
    """Test assignment of a useragent."""
    lp = LogParser(42)
    lp.useragent = "Mozilla/4.0"
    assert lp.useragent == "Mozilla/4.0"


def test_property_quantity():
    """Check the number of properties.

    This test ensures that the length of the list of labels matches the
    number of properties in a LogParser object. This is just a sanity
    check if I start adding or deleting properties in the class.
    """
    lp = LogParser("dummy")
    assert len(vars(lp)) == len(LogParser._labels)
