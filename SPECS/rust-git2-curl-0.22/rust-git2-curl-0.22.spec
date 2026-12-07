# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name git2-curl
%global full_version 0.22.1
%global pkgname git2-curl-0.22

Name:           rust-git2-curl-0.22
Version:        0.22.1
Release:        %autorelease
Summary:        Rust crate "git2-curl"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-lang/git2-rs
#!RemoteAsset:  sha256:96ab7589056d2981577153df746056a195c14c91abd5119bcc235f86d1a217e0
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(curl-0.4/default) >= 0.4.33
Requires:       crate(git2-0.21) >= 0.21.0
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(url-2/default) >= 2.5.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Intended to be used with the git2 crate.
Source code for takopackized Rust crate "git2-curl"

%package     -n %{name}+zlib-ng-compat
Summary:        Backend for an HTTP transport in libgit2 powered by libcurl - feature "zlib-ng-compat"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(curl-0.4/zlib-ng-compat) >= 0.4.33
Requires:       crate(git2-0.21/zlib-ng-compat) >= 0.21.0
Provides:       crate(%{pkgname}/zlib-ng-compat) = %{version}

%description -n %{name}+zlib-ng-compat
Intended to be used with the git2 crate.
This metapackage enables feature "zlib-ng-compat" for the Rust git2-curl crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
