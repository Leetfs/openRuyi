# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           service
%define go_import_path  github.com/kardianos/service

Name:           go-github-kardianos-service
Version:        1.3.0
Release:        %autorelease
Summary:        Cross-platform system service library for Go
License:        Zlib
URL:            https://github.com/kardianos/service
#!RemoteAsset:  sha256:7f5a9e8aff8bff4ab6764f23db05f6c3414150463227180465df490039c0073d
Source0:        https://github.com/kardianos/service/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Headless OBS build roots lack a running init system, causing Platform() to fall back to unix-systemv.
BuildOption(check):  -skip '^TestPlatformName$'

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/kardianos/service) = %{version}

%description
Package service provides a cross-platform API to install, uninstall, start,
stop, and run Go programs as system services across Linux, macOS, and Windows.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
