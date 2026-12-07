# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name sequoia-net
%global full_version 0.32.0
%global pkgname sequoia-net-0.32

Name:           rust-sequoia-net-0.32
Version:        0.32.0
Release:        %autorelease
Summary:        Rust crate "sequoia-net"
License:        LGPL-2.0-or-later
URL:            https://sequoia-pgp.org/
#!RemoteAsset:  sha256:f382922159dee58ef2a4302115528aa4c4955654676454832a693c0e89f2d737
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(anyhow-1/default) >= 1.0.18
Requires:       crate(async-trait-0.1/default) >= 0.1.0
Requires:       crate(base64-0.21/default) >= 0.21.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(libc-0.2/default) >= 0.2.0
Requires:       crate(percent-encoding-2/default) >= 2.1.0
Requires:       crate(sequoia-openpgp-2) >= 2.0.0
Requires:       crate(thiserror-1/default) >= 1.0.0
Requires:       crate(url-2/default) >= 2.1.0
Requires:       crate(windows-sys-0.61/default) >= 0.61.0
Requires:       crate(windows-sys-0.61/wdk) >= 0.61.0
Requires:       crate(z-base-32-0.1/default) >= 0.1.2

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "sequoia-net"

%package     -n %{name}+dane-client
Summary:        Network services for OpenPGP - feature "dane-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(hickory-resolver-0.26/default) >= 0.26.0
Requires:       crate(hickory-resolver-0.26/dnssec-aws-lc-rs) >= 0.26.0
Provides:       crate(%{pkgname}/dane-client) = %{version}

%description -n %{name}+dane-client
This metapackage enables feature "dane-client" for the Rust sequoia-net crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+isahc
Summary:        Network services for OpenPGP - feature "isahc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-0.3/default) >= 0.3.0
Requires:       crate(isahc-2/default) >= 2.0.1
Provides:       crate(%{pkgname}/isahc) = %{version}

%description -n %{name}+isahc
This metapackage enables feature "isahc" for the Rust sequoia-net crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest
Summary:        Network services for OpenPGP - feature "reqwest" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-util-0.3/default) >= 0.3.0
Requires:       crate(reqwest-0.13/default) >= 0.13.0
Requires:       crate(reqwest-0.13/stream) >= 0.13.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
This metapackage enables feature "reqwest" for the Rust sequoia-net crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
