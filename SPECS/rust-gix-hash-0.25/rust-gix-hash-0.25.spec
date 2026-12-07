# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-hash
%global full_version 0.25.1
%global pkgname gix-hash-0.25

Name:           rust-gix-hash-0.25
Version:        0.25.1
Release:        %autorelease
Summary:        Rust crate "gix-hash"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:cb0926d3819c837750b4e03c7754901e73f68b8c9b690753a6372a1bed4eedce
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(faster-hex-0.10/std) >= 0.10.0
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-hash"

%package     -n %{name}+document-features
Summary:        Borrowed and owned git hash digests used to identify git objects - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-hash crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Borrowed and owned git hash digests used to identify git objects - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(faster-hex-0.10/serde) >= 0.10.0
Requires:       crate(faster-hex-0.10/std) >= 0.10.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-hash crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Borrowed and owned git hash digests used to identify git objects - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sha1-checked-0.10) >= 0.10.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-hash crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Borrowed and owned git hash digests used to identify git objects - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sha2-0.11) >= 0.11.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-hash crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
