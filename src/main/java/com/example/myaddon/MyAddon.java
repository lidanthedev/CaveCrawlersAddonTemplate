package com.example.myaddon;

import com.example.myaddon.abilities.SparkAbility;
import me.lidan.cavecrawlers.CaveCrawlers;
import org.bukkit.plugin.java.JavaPlugin;

public final class MyAddon extends JavaPlugin {
    @Override
    public void onEnable() {
        CaveCrawlers.getAPI().getAbilityAPI().registerAbility("MYADDON_SPARK", new SparkAbility());
    }
}
