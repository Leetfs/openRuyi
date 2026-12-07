# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-filter
%global full_version 0.32.0
%global pkgname gix-filter-0.32

Name:           rust-gix-filter-0.32
Version:        0.32.0
Release:        %autorelease
Summary:        Rust crate "gix-filter"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:6644fb2ef97928c278675b239f366b457103d7e436f811d27331a8daf212759c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(encoding-rs-0.8/default) >= 0.8.32
Requires:       crate(gix-attributes-0.33/default) >= 0.33.2
Requires:       crate(gix-command-0.9/default) >= 0.9.1
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-packetline-0.21/blocking-io) >= 0.21.5
Requires:       crate(gix-packetline-0.21/default) >= 0.21.5
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-quote-0.7/default) >= 0.7.2
Requires:       crate(gix-trace-0.1/default) >= 0.1.20
Requires:       crate(gix-utils-0.3/default) >= 0.3.3
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-filter"

%package     -n %{name}+sha1
Summary:        The gitoxide project implementing git filters - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-filter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project implementing git filters - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-filter crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
