from dissect.cstruct import cstruct

c_defs = """

typedef struct {
    uint32_t    uuid1;
    uint16_t    uuid2;
    uint16_t    uuid3;
    uint16_t    uuid4;
    uint48      uuid5;
} LinkCLSID;

typedef struct {
    uint32_t    dwLowDateTime;
    uint32_t    dwHighDateTime;
} FILETIME;

typedef struct {
    char HasLinkTargetIDList         : 1;
    char HasLinkInfo                 : 1;
    char HasName                     : 1;
    char HasRelativePath             : 1;
    char HasWorkingDir               : 1;
    char HasArguments                : 1;
    char HasIconLocation             : 1;
    char IsUnicode                   : 1;
    char ForceNoLinkInfo             : 1;
    char HasExpString                : 1;
    char RunInSeparateProcess        : 1;
    char Unused1                     : 1;
    char HasDarwinID                 : 1;
    char RunAsUser                   : 1;
    char HasExpIcon                  : 1;
    char NoPidAlias                  : 1;
    char Unused2                     : 1;
    char RunWithShimLayer            : 1;
    char ForceNoLinkTrack            : 1;
    char EnableTargetMetadata        : 1;
    char DisableLinkPathTracking     : 1;
    char DisableKnownFolderTracking  : 1;
    char DisableKnownFolderAlias     : 1;
    char AllowLinkToLink             : 1;
    char UnaliasOnSave               : 1;
    char PreferEnvironmentPath       : 1;
    char KeepLocalIDListForUNCTarget : 1;
    char padding                     : 5;
} LinkFlags;

typedef struct {
    char FILE_ATTRIBUTE_READONLY             : 1;
    char FILE_ATTRIBUTE_HIDDEN               : 1;
    char FILE_ATTRIBUTE_SYSTEM               : 1;
    char Reserved1                           : 1;
    char FILE_ATTRIBUTE_DIRECTORY            : 1;
    char FILE_ATTRIBUTE_ARCHIVE              : 1;
    char Reserved2                           : 1;
    char FILE_ATTRIBUTE_NORMAL               : 1;
    char FILE_ATTRIBUTE_TEMPORARY            : 1;
    char FILE_ATTRIBUTE_SPARSE_FILE          : 1;
    char FILE_ATTRIBUTE_REPARSE_POINT        : 1;
    char FILE_ATTRIBUTE_COMPRESSED           : 1;
    char FILE_ATTRIBUTE_OFFLINE              : 1;
    char FILE_ATTRIBUTE_NOT_CONTENT_INDEXED  : 1;
    char FILE_ATTRIBUTE_ENCRYPTED            : 1;
    char padding1                            : 1; // cstruct does not support straddled bitfields; therefor we split
    uint16_t padding2                          : 1; // up the date in the largest possible units as these are unused bits
} FileAttributes;

enum ShowCommand : uint32_t{
    SW_SHOWNORMAL       = 0x00000001,
    SW_SHOWMAXIMIZED    = 0x00000003,
    SW_SHOWMINNOACTIVE  = 0x00000007
};

enum HotKeyKeys : uint8_t{
    KEY_NONE    = 0x00,
    KEY_0       = 0x30,
    KEY_1       = 0x31,
    KEY_2       = 0x32,
    KEY_3       = 0x33,
    KEY_4       = 0x34,
    KEY_5       = 0x35,
    KEY_6       = 0x36,
    KEY_7       = 0x37,
    KEY_8       = 0x38,
    KEY_9       = 0x39,
    KEY_A       = 0x41,
    KEY_B       = 0x42,
    KEY_C       = 0x43,
    KEY_D       = 0x44,
    KEY_E       = 0x45,
    KEY_F       = 0x46,
    KEY_G       = 0x47,
    KEY_H       = 0x48,
    KEY_I       = 0x49,
    KEY_J       = 0x4A,
    KEY_K       = 0x4B,
    KEY_L       = 0x4C,
    KEY_M       = 0x4D,
    KEY_N       = 0x4E,
    KEY_O       = 0x4F,
    KEY_P       = 0x50,
    KEY_Q       = 0x51,
    KEY_R       = 0x52,
    KEY_S       = 0x53,
    KEY_T       = 0x54,
    KEY_U       = 0x55,
    KEY_V       = 0x56,
    KEY_W       = 0x57,
    KEY_X       = 0x58,
    KEY_Y       = 0x59,
    KEY_Z       = 0x5A,

    VK_F1       = 0x70,
    VK_F2       = 0x71,
    VK_F3       = 0x72,
    VK_F4       = 0x73,
    VK_F5       = 0x74,
    VK_F6       = 0x75,
    VK_F7       = 0x76,
    VK_F8       = 0x77,
    VK_F9       = 0x78,
    VK_F10      = 0x79,
    VK_F11      = 0x7A,
    VK_F12      = 0x7B,
    VK_F13      = 0x7C,
    VK_F14      = 0x7D,
    VK_F15      = 0x7E,
    VK_F16      = 0x7F,
    VK_F17      = 0x80,
    VK_F18      = 0x81,
    VK_F19      = 0x82,
    VK_F20      = 0x83,
    VK_F21      = 0x84,
    VK_F22      = 0x85,
    VK_F23      = 0x86,
    VK_F24      = 0x87,
    VK_NUMLOCK  = 0x90,
    VK_SCROLL   = 0x91,
};

typedef struct {
    char HOTKEYF_SHIFT   : 1;
    char HOTKEYF_CONTROL : 1;
    char HOTKEYF_ALT     : 1;
    char padding         : 5;
} ModifierKeys;

typedef struct {
    HotKeyKeys      HotKeys;
    ModifierKeys    ModifierKeys;
} HotKey;

typedef struct {
    uint32_t        HeaderSize;
    uint8_t        	LinkCLSID[16];
    LinkFlags       LinkFlags;
    FileAttributes  FileAttributes;
    uint64_t        CreationTime;
    uint64_t        AccessTime;
    uint64_t        WriteTime;
    uint32_t        FileSize;
    uint32_t        IconIndex;
    ShowCommand     ShowCommand;
    HotKey          HotKey;
} ShellLinkHeader;

typedef struct {
    uint16_t    ItemIDSize;
    char        Data[ItemIDSize-2];
} ItemID;

typedef struct {
    ItemID      ItemIDList;
    uint16_t    TerminalID;
} IDList;

typedef struct {
    uint16_t    TerminalID;
} TerminalID;

typedef struct {
    uint16_t    IDListSize;
} LinkTargetIDList;

typedef struct {
    char    VolumeIDAndLocalBasePath                : 1;
    char    CommonNetworkRelativeLinkAndPathSuffix  : 1;
    uint24  buffer                                  : 1;
} LinkInfoFlags;

enum DriveType : uint32_t{
    DRIVE_UNKNOWN       = 0x00000000,
    DRIVE_NO_ROOT_DIR   = 0x00000001,
    DRIVE_REMOVABLE     = 0x00000002,
    DRIVE_FIXED         = 0x00000003,
    DRIVE_REMOTE        = 0x00000004,
    DRIVE_CDROM         = 0x00000005,
    DRIVE_RAMDISK       = 0x00000006
};

typedef struct {
    uint32_t    VolumeIDSize;
    DriveType   DriveType;
    uint32_t    DriveSerialNumber;
    uint32_t    VolumeLabelOffset;
    //uint32_t  VolumeLabelOffsetUnicode;
    char        Data[VolumeIDSize-16];
} VolumeID;

typedef struct {
    uint32_t        LinkInfoSize;
    uint32_t        LinkInfoHeaderSize;
    LinkInfoFlags   LinkInfoFlags;
    uint32_t        VolumeIDOffset;
    uint32_t        LocalBasePathOffset;
    uint32_t        CommonNetworkRelativeLinkOffset;
    uint32_t        CommonPathSuffixOffset;
} LinkInfo;

typedef struct {
    uint16_t    CountCharacters;
    char        String[CountCharacters * 2];
} StringU16;

typedef struct {
    uint16_t    CountCharacters;
    char        String[CountCharacters];
} String;

enum BlockSignature : uint32_t{
    ENVIRONMENT_PROPS               = 0xa0000001,
    CONSOLE_PROPS                   = 0xa0000002,
    TRACKER_PROPS                   = 0xa0000003,
    CONSOLE_FE_PROPS                = 0xa0000004,
    SPECIAL_FOLDER_PROPS            = 0xa0000005,
    DARWIN_PROPS                    = 0xa0000006,
    ICON_ENVIRONMENT_PROPS          = 0xa0000007,
    SHIM_PROPS                      = 0xa0000008,
    PROPERTY_STORE_PROPS            = 0xa0000009,
    KNOWN_FOLDER_PROPS              = 0xa000000b,
    VISTA_AND_ABOVE_IDLIST_PROPS    = 0xa000000c,
};

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
} BlockHeader;

enum FillAttributes : uint16_t {
    FOREGROUND_BLUE         = 0x0001,
    FOREGROUND_GREEN        = 0x0002,
    FOREGROUND_RED          = 0x0004,
    FOREGROUND_INTENSITY    = 0x0008,
    BACKGROUND_BLUE         = 0x0010,
    BACKGROUND_GREEN        = 0x0020,
    BACKGROUND_RED          = 0x0040,
    BACKGROUND_INTENSITY    = 0x0080,
};

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    FillAttributes  FillAttributes;
    FillAttributes  PopupFillAttributes;
    uint16_t        ScreenBufferSizeX;
    uint16_t        ScreenBufferSizeY;
    uint16_t        WindowSizeX;
    uint16_t        WindowSizeY;
    uint16_t        WindowOriginX;
    uint16_t        WindowOriginY;
    uint32_t        Unused1;
    uint32_t        Unused2;
    uint32_t        FontSize;
    uint32_t        FontFamily;
    uint32_t        FontWeight;
    uint8_t         FaceName[64];
    uint32_t        CursorSize;
    uint32_t        FullScreen;
    uint32_t        QuickEdit;
    uint32_t        InsertMode;
    uint32_t        AutoPosition;
    uint32_t        HistoryBufferSize;
    uint32_t        NumberOfHistoryBuffers;
    uint32_t        HistoryNoDup;
    uint32_t        ColorTable[16];
} ConsoleDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    uint32_t        CodePage;
} ConsoleFEDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    char            DarwinDataAnsi[260];
    char            DarwinDataUnicode[520];
} DarwinDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    char            TargetAnsi[260];
    char            TargetUnicode[520];
} EnvironmentVariableDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    char            TargetAnsi[260];
    char            TargetUnicode[520];
} IconEnvironmentDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    uint128_t       KnownFolderID;
    uint32_t        Offset;
} KnownFolderDataBlock;

enum PropertyType : uint16_t {
    VT_EMPTY                =   0x0000, //  MUST be zero bytes in length
    VT_NULL                 =   0x0001, //  MUST be zero bytes in length
    VT_I2                   =   0x0002, //  MUST be a 16-bit signed integer, followed by zero padding to 4 bytes
    VT_I4                   =   0x0003, //  MUST be a 32-bit signed integer
    VT_R4                   =   0x0004, //  MUST be a 4-byte (single-precision) IEEE floating-point number
    VT_R8                   =   0x0005, //  MUST be a 8-byte (double-precision) IEEE floating-point number
    VT_CY                   =   0x0006, //  MUST be a CURRENCY (Packet Version)
    VT_DATE                 =   0x0007, //  MUST be a DATE (Packet Version)
    VT_BSTR                 =   0x0008, //  MUST be a CodePageString
    VT_ERROR                =   0x000A, //  MUST be a 32-bit unsigned integer representing an HRESULT, as specified in MS-DTYP Section 2.2.18
    VT_BOOL                 =   0x000B, //  MUST be a VARIANT_BOOL as specified in MS-OAUT section 2.2.27, followed by zero padding to 4 bytes
    VT_DECIMAL              =   0x000E, //  MUST be a DECIMAL (Packet Version)
    VT_I1                   =   0x0010, //  MUST be a 1-byte signed integer, followed by zero padding to 4 bytes
    VT_UI1                  =   0x0011, //  MUST be a 1-byte unsigned integer, followed by zero padding to 4 bytes
    VT_UI2                  =   0x0012, //  MUST be a 2-byte unsigned integer, followed by zero padding to 4 bytes
    VT_UI4                  =   0x0013, //  MUST be a 4-byte unsigned integer, followed by zero padding to 4 bytes
    VT_I8                   =   0x0014, //  MUST be an 8-byte signed integer
    VT_UI8                  =   0x0015, //  MUST be a 8-byte unsigned integer
    VT_INT                  =   0x0016, //  MUST be a 4-byte signed integer
    VT_UINT                 =   0x0017, //  MUST be a 4-byte unsigned integer
    VT_LPSTR                =   0x001E, //  MUST be a CodePageString
    VT_LPWSTR               =   0x001F, //  MUST be a UnicodeString
    VT_FILETIME             =   0x0040, //  MUST be a FILETIME (Packet Version)
    VT_BLOB                 =   0x0041, //  MUST be a BLOB
    VT_STREAM               =   0x0042, //  MUST be a IndirectPropertyName; MUST have a stream element with this name
    VT_STORAGE              =   0x0043, //  MUST be an IndirectPropertyName; MUST have a storage element with this name
    VT_STREAMED_OBJECT      =   0x0044, //  MUST be an IndirectPropertyName; MUST have a stream element with this name
    VT_STORED_OBJECT        =   0x0045, //  MUST be an IndirectPropertyName; MUST have a storage element with this name
    VT_BLOB_OBJECT          =   0x0046, //  MUST be a BLOB
    VT_CF                   =   0x0047, //  MUST be a ClipboardData
    VT_CLSID                =   0x0048, //  MUST be a GUID (Packet Version)
    VT_VERSIONED_STREAM     =   0x0049, //  MUST be a VersionedStream; MUST have a stream element with the name in the StreamName field
    VT_VECTOR | VT_I2       =   0x1002, //  MUST be a VectorHeader followed by a sequence of 16-bit signed integers, followed by zero padding to a total length that is multiple of 4 bytes
    VT_VECTOR | VT_I4       =   0x1003, //  MUST be a VectorHeader followed by a sequence of 32-bit signed integers
    VT_VECTOR | VT_R4       =   0x1004, //  MUST be a VectorHeader followed by a sequence of 4-byte (single-precision) IEEE floating-point numbers
    VT_VECTOR | VT_R8       =   0x1005, //  MUST be a VectorHeader followed by a sequence of 8-byte (double-precision) IEEE floating-point numbers
    VT_VECTOR | VT_CY       =   0x1006, //  MUST be a VectorHeader followed by a sequence of CURRENCY (Packet Version) packets
    VT_VECTOR | VT_DATE     =   0x1007, //  MUST be a VectorHeader followed by a sequence of DATE (Packet Version) packets
    VT_VECTOR | VT_BSTR     =   0x1008, //  MUST be a VectorHeader followed by a sequence of CodePageString packets
    VT_VECTOR | VT_ERROR    =   0x100A, //  MUST be a VectorHeader followed by a sequence of 32-bit unsigned integers representing HRESULTs, as specified in MS-DTYP section 2.2.18
    VT_VECTOR | VT_BOOL     =   0x100B, //  MUST be a VectorHeader followed by a sequence of VARIANT_BOOL as specified in MS-OAUT section 2.2.27, followed by padding to a total length that is a multiple of 4 bytes
    VT_VECTOR | VT_VARIANT  =   0x100C, //  MUST be a VectorHeader followed by a sequence of TypedPropertyValue packets
    VT_VECTOR | VT_I1       =   0x1010, //  MUST be a VectorHeader followed by a sequence of 1-byte signed integers, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_VECTOR | VT_UI1      =   0x1011, //  MUST be a VectorHeader followed by a sequence of 1-byte unsigned integers, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_VECTOR | VT_UI2      =   0x1012, //  MUST be a VectorHeader followed by a sequence of 2-byte unsigned integers, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_VECTOR | VT_UI4      =   0x1013, //  MUST be a VectorHeader followed by a sequence of 4-byte unsigned integers
    VT_VECTOR | VT_I8       =   0x1014, //  MUST be a VectorHeader followed by a sequence of 8-byte signed integers
    VT_VECTOR | VT_UI8      =   0x1015, //  MUST be a VectorHeader followed by a sequence of 8-byte unsigned integers
    VT_VECTOR | VT_LPSTR    =   0x101E, //  MUST be a VectorHeader followed by a sequence of CodePageString packets
    VT_VECTOR | VT_LPWSTR   =   0x101F, //  MUST be a VectorHeader followed by a sequence of UnicodeString packets
    VT_VECTOR | VT_FILETIME =   0x1040, //  MUST be a VectorHeader followed by a sequence of FILETIME (Packet Version) packets
    VT_VECTOR | VT_CF       =   0x1047, //  MUST be a VectorHeader followed by a sequence of ClipboardData packets
    VT_VECTOR | VT_CLSID    =   0x1048, //  MUST be a VectorHeader followed by a sequence of GUID (Packet Version) packets
    VT_ARRAY | VT_I2        =   0x2002, //  MUST be an ArrayHeader followed by a sequence of 16-bit signed integers, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_ARRAY | VT_I4        =   0x2003, //  MUST be an ArrayHeader followed by a sequence of 32-bit signed integers
    VT_ARRAY | VT_R4        =   0x2004, //  MUST be an ArrayHeader followed by a sequence of 4-byte (single-precision) IEEE floating point numbers
    VT_ARRAY | VT_R8        =   0x2005, //  MUST be an ArrayHeader followed by a sequence of 8-byte (double-precision) IEEE floating point numbers
    VT_ARRAY | VT_CY        =   0x2006, //  MUST be an ArrayHeader followed by a sequence of CURRENCY (Packet Version) packets
    VT_ARRAY | VT_DATE      =   0x2007, //  MUST be an ArrayHeader followed by a sequence of DATE (Packet Version) packets
    VT_ARRAY | VT_BSTR      =   0x2008, //  MUST be an ArrayHeader followed by a sequence of CodePageString packets
    VT_ARRAY | VT_ERROR     =   0x200A, //  MUST be an Arrayheader followed by a sequence of 32-bit unsigned integers representing HRESULTs, as specified in MS-DTYP section 2.2.18
    VT_ARRAY | VT_BOOL      =   0x200B, //  MUST be an ArrayHeader followed by a sequence of VARIANT_BOOL as specified in MS-OAUT section 2.2.27, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_ARRAY | VT_VARIANT   =   0x200C, //  MUST be an ArrayHeader followed by a sequence of VARIANT (Packet Version) packets
    VT_ARRAY | VT_DECIMAL   =   0x200E, //  MUST be an ArrayHeader followed by a sequence of DECIMAL (Packet Version) packets
    VT_ARRAY | VT_I1        =   0x2010, //  MUST be an Arrayheader followed by a sequence of 1-byte signed integers, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_ARRAY | VT_UI1       =   0x2011, //  MUST be an ArrayHeader followed by a sequence of 1-byte unsigned integers, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_ARRAY | VT_UI2       =   0x2012, //  MUST be an ArrayHeader followed by a sequence of 2-byte unsigned integers, followed by zero padding to a total length that is a multiple of 4 bytes
    VT_ARRAY | VT_UI4       =   0x2013, //  MUST be an ArrayHeader followed by a sequence of 4-byte unsigned integers
    VT_ARRAY | VT_INT       =   0x2016, //  MUST be an ArrayHeader followed by a sequence of 4-byte signed integers
    VT_ARARY | VT_UINT      =   0x2017, //  MUST be an ArrayHeader followed by a sequence of 4-byte unsigned integers
};

typedef struct {
    PropertyType    Type;
    uint16_t        Padding;
} TypedPropertyValue;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    uint8_t			Data[BlockSize-8];
} PropertyStoreDataBlock;

typedef struct {
    uint32_t    StorageSize;
    uint32_t    Version;
    uint128_t   FormatID;
    uint8_t		Data[StorageSize-24];
} SerialisedPropertyStorage;

typedef struct {
    uint32_t            ValueSize;
    uint32_t            NameSize;
    uint8_t             Reserved;   // has to be 0x00
    //      Name variable null-terminated string
    TypedPropertyValue  Value;      //  A TypedPropertyValue struct as specified in MS-OLEPS Section 2.15
} SerialisedPropertyValueStringName;

typedef struct {
    uint32_t            ValueSize;
    uint32_t            ID;
    uint8_t             Reserved;   //  Must be 0x00
    TypedPropertyValue  Value;      //  A TypedPropertyValue struct as specified in MS-OLEPS Section 2.15
    uint8_t             Data[ValueSize-13];
} SerialisedPropertyValueIntegerName;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    char            LayerName[BlockSize-8];
} ShimDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    uint32_t        SpecialFolderID;
    uint32_t        Offset;
} SpecialFolderDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
    uint32_t        Length;
    uint32_t        Version;
    char            MachineID[16];
    uint128_t       Droid[2];
    uint128_t       DroidBirth[2];
} TrackerDataBlock;

typedef struct {
    uint32_t        BlockSize;
    BlockSignature  BlockSignature;
} VistaAndAboveIDListDataBlock;

typedef struct {
    char    ValidDevice     :1;
    char    ValidNetType    :1;
    uint24  padding1        :1;
} CommonNetworkRelativeLinkFlags;

enum NetworkProviderType : uint32_t{
    WNNC_NET_AVID           = 0x001A0000,
    WNNC_NET_DOCUSPACE      = 0x001B0000,
    WNNC_NET_MANGOSOFT      = 0x001C0000,
    WNNC_NET_SERNET         = 0x001D0000,
    WNNC_NET_RIVERFRONT1    = 0x001E0000,
    WNNC_NET_RIVERFRONT2    = 0x001F0000,
    WNNC_NET_DECORB         = 0x00200000,
    WNNC_NET_PROTSTOR       = 0x00210000,
    WNNC_NET_FJ_REDIR       = 0x00220000,
    WNNC_NET_DISTINCT       = 0x00230000,
    WNNC_NET_TWINS          = 0x00240000,
    WNNC_NET_RDR2SAMPLE     = 0x00250000,
    WNNC_NET_CSC            = 0x00260000,
    WNNC_NET_3IN1           = 0x00270000,
    WNNC_NET_EXTENDNET      = 0x00290000,
    WNNC_NET_STAC           = 0x002A0000,
    WNNC_NET_FOXBAT         = 0x002B0000,
    WNNC_NET_YAHOO          = 0x002C0000,
    WNNC_NET_EXIFS          = 0x002D0000,
    WNNC_NET_DAV            = 0x002E0000,
    WNNC_NET_KNOWARE        = 0x002F0000,
    WNNC_NET_OBJECT_DIRE    = 0x00300000,
    WNNC_NET_MASFAX         = 0x00310000,
    WNNC_NET_HOB_NFS        = 0x00320000,
    WNNC_NET_SHIVA          = 0x00330000,
    WNNC_NET_IBMAL          = 0x00340000,
    WNNC_NET_LOCK           = 0x00350000,
    WNNC_NET_TERMSRV        = 0x00360000,
    WNNC_NET_SRT            = 0x00370000,
    WNNC_NET_QUINCY         = 0x00380000,
    WNNC_NET_OPENAFS        = 0x00390000,
    WNNC_NET_AVID1          = 0x003A0000,
    WNNC_NET_DFS            = 0x003B0000,
    WNNC_NET_KWNP           = 0x003C0000,
    WNNC_NET_ZENWORKS       = 0x003D0000,
    WNNC_NET_DRIVEONWEB     = 0x003E0000,
    WNNC_NET_VMWARE         = 0x003F0000,
    WNNC_NET_RSFX           = 0x00400000,
    WNNC_NET_MFILES         = 0x00410000,
    WNNC_NET_MS_NFS         = 0x00420000,
    WNNC_NET_GOOGLE         = 0x00430000
};

typedef struct {
    uint32_t                        CommonNetworkRelativeLinkSize;
    CommonNetworkRelativeLinkFlags  CommonNetworkRelativeLinkFlags;
    uint32_t                        NetNameOffset;
    uint32_t                        DeviceNameOffset;
    NetworkProviderType             NetworkProviderType;
} CommonNetworkRelativeLink;

enum LinkItemSortClass : uint8_t {
    INTERNET_EXPLORER   = 0x00,
    LIBRARIES           = 0x42,
    USERS               = 0x44,
    MY_DOCUMENTS        = 0x48,
    MY_COMPUTER         = 0x50,
    MY_NETWORK_PLACES   = 0x58
    RECYCLE_BIN         = 0x60,
    INTERNET_EXPLORER   = 0x68,
    UNKNOWN             = 0x70,
    MY_GAMES            = 0x80,
};

typedef struct {
    LinkItemSortClass   SortClass;
    uint128_t           GUID;
} RootFolderShellItem;

enum FileEntryShellType : uint8_t {
    DIRECTORY           = 0x1,
    FILE                = 0x2,
    UNICODE_STRINGS     = 0x4,
    UNKNOWN             = 0x8,
    CLASS_IDENTIFIER    = 0x80,
};

enum FileAttributeFlags  : uint16_t {
    FILE_ATTRIBUTE_READONLY             = 0x0001,
    FILE_ATTRIBUTE_HIDDEN               = 0x0002,
    FILE_ATTRIBUTE_SYSTEM               = 0x0004,
    FILE_ATTRIBUTE_LABEL                = 0x0008,
    FILE_ATTRIBUTE_DIRECTORY            = 0x0010,
    FILE_ATTRIBUTE_DIRECTORY_READONLY   = FILE_ATTRIBUTE_DIRECTORY | FILE_ATTRIBUTE_READONLY,
    FILE_ATTRIBUTE_ARCHIVE              = 0x0020,
    FILE_ATTRIBUTE_DEVICE               = 0x0040,
    FILE_ATTRIBUTE_NORMAL               = 0x0080,
    FILE_ATTRIBUTE_TEMPORARY            = 0x0100,
    FILE_ATTRIBUTE_SPARSE_FILE          = 0x0200,
    FILE_ATTRIBUTE_REPARSE_POINT        = 0x0400,
    FILE_ATTRIBUTE_COMPRESSED           = 0x0800,
    FILE_ATTRIBUTE_OFFLINE              = 0x1000,
    FILE_ATTRIBUTE_NOT_CONTENT_INDEXED  = 0x2000,
    FILE_ATTRIBUTE_ENCRYPTED            = 0x4000,
    FILE_ATTRIBUTE_INTEGRITY_STREAM     = 0x8000,
};

typedef struct {
    uint8_t             Unknown1;
    uint32_t            FileSize;
    uint32_t            LastModificationDate;
    FileAttributeFlags  FileAttributeFlags;
} FileEntryShellItem;

enum ExtensionVersion : uint16_t {
    WINDOWS_XP      = 0x3,
    WINDOWS_VISTA   = 0x7,
    WINDOWS_7_80    = 0x8,
    WINDOWS_81_10   = 0x9,
};

typedef struct {
    uint16_t            ExtensionSize;
    ExtensionVersion    ExtensionVersion;
    uint32_t            ExtensionSignature;
} ExtensionBlock;

typedef struct {
    uint48      MFTEntryIndex;
    uint16_t    SequenceNumber;
} NTFSFileReference;

typedef struct {
    uint8_t     Flags;
    char        VolumeName[20];
} VolumeShellItem;

typedef struct {
    uint16_t    Unknown1;
    uint16_t    ItemSize;
    uint32_t    Signature;
    uint32_t    Unknown3;
    uint32_t    Unknown4;
    uint32_t    Unknown5;
} ApplicationShellItem;

"""

c_lnk = cstruct().load(c_defs)
