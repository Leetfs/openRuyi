# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name iommufd-ioctls
%global full_version 0.4.0
%global pkgname iommufd-ioctls-0.4

Name:           rust-iommufd-ioctls-0.4
Version:        0.4.0
Release:        %autorelease
Summary:        Rust crate "iommufd-ioctls"
License:        Apache-2.0
URL:            https://github.com/cloud-hypervisor/iommufd
#!RemoteAsset:  sha256:848d491b399f8551129347bb949870eb3eee2b390e435dc29570a902e166f353
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(iommufd-bindings-0.2/default) >= 0.2.0
Requires:       crate(libc-0.2/default) >= 0.2.39
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(thiserror-2/default) >= 2.0.17
Requires:       crate(vmm-sys-util-0.15/default) >= 0.15.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "iommufd-ioctls"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
