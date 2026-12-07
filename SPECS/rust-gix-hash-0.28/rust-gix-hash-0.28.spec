# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-hash
%global full_version 0.28.1
%global pkgname gix-hash-0.28

Name:           rust-gix-hash-0.28
Version:        0.28.1
Release:        %autorelease
Summary:        Rust crate "gix-hash"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:b4802ffb87e051795822bfdaa8ab9075b23e316684f7054e6ce4a246b2b76f4e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(faster-hex-0.10/std) >= 0.10.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-hash"

%package     -n %{name}+bstr
Summary:        Borrowed and owned git hash digests used to identify git objects - feature "bstr"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/alloc) >= 1.12.0
Provides:       crate(%{pkgname}/bstr) = %{version}

%description -n %{name}+bstr
This metapackage enables feature "bstr" for the Rust gix-hash crate, by pulling in any additional dependencies needed by that feature.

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
Requires:       crate(faster-hex-0.10/serde) >= 0.10.1
Requires:       crate(faster-hex-0.10/std) >= 0.10.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-hash crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Borrowed and owned git hash digests used to identify git objects - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sha1dc-0.1/std) >= 0.1.3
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
