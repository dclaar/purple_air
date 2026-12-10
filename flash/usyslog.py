"""
This syslog client can send UDP packets to a remote syslog server.

For more information, see RFC 3164.
"""
try:
  import usocket
except ImportError:
  import socket as usocket
import time

# Facility constants
F_KERN = 0
F_USER = 1
F_MAIL = 2
F_DAEMON = 3
F_AUTH = 4
F_SYSLOG = 5
F_LPR = 6
F_NEWS = 7
F_UUCP = 8
F_CRON = 9
F_AUTHPRIV = 10
F_FTP = 11
F_NTP = 12
F_AUDIT = 13
F_ALERT = 14
F_CLOCK = 15
F_LOCAL0 = 16
F_LOCAL1 = 17
F_LOCAL2 = 18
F_LOCAL3 = 19
F_LOCAL4 = 20
F_LOCAL5 = 21
F_LOCAL6 = 22
F_LOCAL7 = 23

# Severity constants (Names reasonably shortened
S_EMERG = 0
S_ALERT = 1
S_CRIT = 2
S_ERR = 3
S_WARN = 4
S_NOTICE = 5
S_INFO = 6
S_DEBUG = 7

WeekDay = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


class SyslogClient:
    def __init__(self, facility=F_USER):
        self._facility = facility

    def log(self, severity, msg):
        pass

    def alert(self, msg):
        self.log(S_ALERT, msg)

    def critical(self, msg):
        self.log(S_CRIT, msg)

    def error(self, msg):
        self.log(S_ERR, msg)

    def debug(self, msg):
        self.log(S_DEBUG, msg)

    def info(self, msg):
        self.log(S_INFO, msg)

    def notice(self, msg):
        self.log(S_NOTICE, msg)

    def warning(self, msg):
        self.log(S_WARN, msg)


class UDPClient(SyslogClient):
    def __init__(
        self, ip='127.0.0.1', my_ip='127.0.0.1', port=514, facility=F_USER):
        self._addr = usocket.getaddrinfo(ip, port)[0][4]
        self._sock = usocket.socket(usocket.AF_INET, usocket.SOCK_DGRAM)
        self._my_ip = my_ip
        super().__init__(facility)

    def log(self, severity, msg):
        year, _ , mday, hour, minute, second, weekday = list(time.localtime())[0:7]
        time_string = '%s %2s %s:%s:%s' % (
            WeekDay[weekday], mday, hour, minute, second)
        data = "<%d>%s %s %s" % (
            severity + (self._facility << 3),
            time_string,
            self._my_ip,
            msg)
        self._sock.sendto(data.encode(), self._addr)
        
    def close(self):
        self._sock.close()

