rule Paker_Synthetic_Marker
{
    strings:
        $marker = "harmless synthetic marker"
    condition:
        $marker
}
