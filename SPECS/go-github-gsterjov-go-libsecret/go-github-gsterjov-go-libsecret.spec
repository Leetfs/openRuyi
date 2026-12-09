# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-libsecret
%define go_import_path  github.com/gsterjov/go-libsecret
%define commit_id       a6f4afe4910cad8688db3e0e9b9ac92ad22d54e1

Name:           go-github-gsterjov-go-libsecret
Version:        0+git20261209.a6f4afe
Release:        %autorelease
Summary:        Native Go client for the freedesktop.org Secret Service D-Bus API
License:        MIT
URL:            https://github.com/gsterjov/go-libsecret
#!RemoteAsset:  sha256:bb30a7c66714fe906a5c1b8a26e8fbf92365c633f9f75f866bfdfcdbbc21a3be
Source0:        https://github.com/gsterjov/go-libsecret/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/godbus/dbus)

Provides:       go(github.com/gsterjov/go-libsecret) = %{version}

Requires:       go(github.com/godbus/dbus)

%description
go-libsecret is a pure Go implementation of the freedesktop.org Secret Service
API over D-Bus for storing and retrieving credentials.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
