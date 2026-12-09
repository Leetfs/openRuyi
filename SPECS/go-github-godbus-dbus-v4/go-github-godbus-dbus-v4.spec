# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dbus
%define go_import_path  github.com/godbus/dbus
%define commit_id       4481cbc300e2df0c0b3cecc18b6c16c6c0bb885d
# Integration tests require a running D-Bus daemon.
%define go_test_ignore_failure 1

Name:           go-github-godbus-dbus-v4
Version:        4.1.0+git20261209.4481cbc
Release:        %autorelease
Summary:        Native Go client bindings for the D-Bus message bus system (v4)
License:        BSD-2-Clause
URL:            https://github.com/godbus/dbus
#!RemoteAsset:  sha256:4b55f846a685348e7f36247b4096135af8f2d34ff25c18ec69319b0bde887b67
Source0:        https://github.com/godbus/dbus/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/godbus/dbus) = %{version}

%description
This package provides the legacy unversioned (v4) github.com/godbus/dbus Go
client bindings for the D-Bus message bus system.

%files
%doc README.markdown
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
