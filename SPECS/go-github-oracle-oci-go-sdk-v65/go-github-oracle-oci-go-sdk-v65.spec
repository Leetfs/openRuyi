# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           oci-go-sdk
%define go_import_path  github.com/oracle/oci-go-sdk/v65
# Exclude example programs with nested modules and external credential requirements.
%define go_test_exclude_glob %{go_import_path}/example*

Name:           go-github-oracle-oci-go-sdk-v65
Version:        65.127.0
Release:        %autorelease
Summary:        Official Go SDK for Oracle Cloud Infrastructure
License:        Apache-2.0 OR UPL-1.0
URL:            https://github.com/oracle/oci-go-sdk
#!RemoteAsset:  sha256:9271671e7f204077911f67464b3e713f295a4bbe73b2bfc835988d657f83cc3e
Source0:        https://github.com/oracle/oci-go-sdk/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Skip objectstorage/transfer tests that invoke common.DefaultConfigProvider()
# and require a local ~/.oci/config tenancy configuration.
BuildOption(check):  -skip '^TestUpload(FileMultiparts|StreamMultiparts|Reqest_initDefaultValues|FileReqest_initDefaultValues|Manager_UploadFile|Manager_UploadStream)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ThalesGroup/crypto11)
BuildRequires:  go(github.com/gofrs/flock)
BuildRequires:  go(github.com/sony/gobreaker/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/youmark/pkcs8)

Provides:       go(github.com/oracle/oci-go-sdk/v65) = %{version}

Requires:       go(github.com/ThalesGroup/crypto11)
Requires:       go(github.com/gofrs/flock)
Requires:       go(github.com/sony/gobreaker/v2)
Requires:       go(github.com/youmark/pkcs8)

%description
This package provides the Go SDK (v65) for Oracle Cloud Infrastructure
services, including common authentication, core compute, and identity clients.

%files
%doc README.md
%license LICENSE.txt NOTICE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
