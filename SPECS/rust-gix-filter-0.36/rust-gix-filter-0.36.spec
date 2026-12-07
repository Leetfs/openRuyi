# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-filter
%global full_version 0.36.1
%global pkgname gix-filter-0.36

Name:           rust-gix-filter-0.36
Version:        0.36.1
Release:        %autorelease
Summary:        Rust crate "gix-filter"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:f8df8d50fda4684c6ec366f75e4082ab6fc3d437d3deec30ff88462710b68d17
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(encoding-rs-0.8/default) >= 0.8.32
Requires:       crate(gix-attributes-0.37/default) >= 0.37.1
Requires:       crate(gix-command-0.12/default) >= 0.12.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-packetline-0.24/blocking-io) >= 0.24.1
Requires:       crate(gix-packetline-0.24/default) >= 0.24.1
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-quote-0.10/default) >= 0.10.1
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(smallvec-1/default) >= 1.15.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-filter"

%package     -n %{name}+sha1
Summary:        The gitoxide project implementing git filters - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-filter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project implementing git filters - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-filter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-helper
Summary:        The gitoxide project implementing git filters - feature "test-helper"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.5/error-print-location) >= 0.5.2
Provides:       crate(%{pkgname}/test-helper) = %{version}

%description -n %{name}+test-helper
This metapackage enables feature "test-helper" for the Rust gix-filter crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
