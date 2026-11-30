package com.lingua.app.ui

import android.net.Uri
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.WindowInsetsSides
import androidx.compose.foundation.layout.displayCutout
import androidx.compose.foundation.layout.only
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.List
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Star
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.navigation.NavGraph.Companion.findStartDestination
import androidx.navigation.NavHostController
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import com.lingua.app.AppViewModel
import com.lingua.app.data.Settings
import com.lingua.app.ui.screens.BookmarksScreen
import com.lingua.app.ui.screens.CardsScreen
import com.lingua.app.ui.screens.ExamDetailScreen
import com.lingua.app.ui.screens.ExamsScreen
import com.lingua.app.ui.screens.ExpressionsScreen
import com.lingua.app.ui.screens.PracticeScreen
import com.lingua.app.ui.screens.ProgressScreen
import com.lingua.app.ui.screens.QuizScreen
import com.lingua.app.ui.screens.QuizSetupScreen
import com.lingua.app.ui.screens.ReviewScreen
import com.lingua.app.ui.screens.StudySettingsScreen
import com.lingua.app.ui.screens.GrammarListScreen
import com.lingua.app.ui.screens.GrammarTopicScreen
import com.lingua.app.ui.screens.HomeScreen
import com.lingua.app.ui.screens.LexemeScreen
import com.lingua.app.ui.screens.LexiconScreen
import com.lingua.app.ui.screens.PlaceholderScreen
import com.lingua.app.ui.screens.PrepositionsScreen
import com.lingua.app.ui.screens.SearchScreen
import com.lingua.app.ui.screens.SettingsScreen
import com.lingua.app.ui.screens.SourcesScreen

private data class Tab(val route: String, val label: String, val icon: ImageVector)

private val tabs = listOf(
    Tab("home", "Inicio", Icons.Filled.Home),
    Tab("lexicon", "Léxico", Icons.AutoMirrored.Filled.List),
    Tab("grammar", "Gramática", Icons.Filled.Info),
    Tab("practice", "Practicar", Icons.Filled.Star),
    Tab("settings", "Ajustes", Icons.Filled.Settings),
)

/** Navegación con argumentos codificados (los identificadores contienen ':' y letras no latinas). */
class Nav(private val nav: NavHostController) {
    fun lexeme(id: String) = nav.navigate("lexeme/${Uri.encode(id)}")
    fun topic(id: String) = nav.navigate("topic/${Uri.encode(id)}")
    fun exam(id: String) = nav.navigate("exam/${Uri.encode(id)}")
    fun topicQuiz(topicId: String, n: Int = 20) = nav.navigate("quiz/grammar?n=$n&topic=${Uri.encode(topicId)}")
    fun go(route: String) = nav.navigate(route)
    fun back() { nav.popBackStack() }
    /** Pulsar una pestaña siempre lleva a su pantalla raíz (comportamiento predecible). */
    fun tab(route: String) = nav.navigate(route) {
        popUpTo(nav.graph.findStartDestination().id) { inclusive = route == "home" }
        launchSingleTop = true
    }
}

@Composable
fun LinguaApp(vm: AppViewModel, settings: Settings) {
    val navController = rememberNavController()
    val nav = Nav(navController)
    val entry by navController.currentBackStackEntryAsState()
    val current = entry?.destination?.route

    Scaffold(
        contentWindowInsets = WindowInsets(0, 0, 0, 0),
        bottomBar = {
            NavigationBar {
                tabs.forEach { t ->
                    NavigationBarItem(
                        selected = current == t.route,
                        onClick = { nav.tab(t.route) },
                        icon = { Icon(t.icon, contentDescription = null) },
                        label = { Text(t.label, maxLines = 1, softWrap = false, overflow = TextOverflow.Ellipsis, style = MaterialTheme.typography.labelSmall) },
                        modifier = Modifier.testTag("tab_${t.route}"),
                    )
                }
            }
        },
    ) { pad ->
        NavHost(
            navController, startDestination = "home",
            modifier = Modifier
                .padding(pad)
                .windowInsetsPadding(WindowInsets.displayCutout.only(WindowInsetsSides.Horizontal)),
        ) {
            composable("home") { HomeScreen(vm, settings, nav) }
            composable("lexicon") { LexiconScreen(vm, settings, nav, initialIrregular = false) }
            composable("irregulars") { LexiconScreen(vm, settings, nav, initialIrregular = true, onBack = nav::back) }
            composable("grammar") { GrammarListScreen(vm, settings, nav, onlyDifficulties = false) }
            composable("difficulties") { GrammarListScreen(vm, settings, nav, onlyDifficulties = true, onBack = nav::back) }
            composable("preps") { PrepositionsScreen(vm, settings, nav) }
            composable("expressions") { ExpressionsScreen(vm, settings, nav) }
            composable("search") { SearchScreen(vm, settings, nav) }
            composable("practice") { PracticeScreen(vm, settings, nav) }
            composable("review/{extra}", arguments = listOf(navArgument("extra") { type = NavType.IntType })) { e ->
                ReviewScreen(vm, settings, nav, e.arguments?.getInt("extra") ?: 0)
            }
            composable("quizsetup/{type}", arguments = listOf(navArgument("type") { type = NavType.StringType })) { e ->
                QuizSetupScreen(vm, settings, nav, e.arguments?.getString("type") ?: "meaning")
            }
            composable(
                "quiz/{type}?levels={levels}&cat={cat}&n={n}&topic={topic}",
                arguments = listOf(
                    navArgument("type") { type = NavType.StringType },
                    navArgument("levels") { type = NavType.StringType; defaultValue = "" },
                    navArgument("cat") { type = NavType.StringType; defaultValue = "" },
                    navArgument("n") { type = NavType.IntType; defaultValue = 15 },
                    navArgument("topic") { type = NavType.StringType; defaultValue = "" },
                ),
            ) { e ->
                val a = e.arguments
                QuizScreen(vm, settings, nav, a?.getString("type") ?: "meaning", a?.getString("levels") ?: "", a?.getString("cat") ?: "",
                    a?.getInt("n") ?: 15, a?.getString("topic")?.let { Uri.decode(it) }?.ifBlank { null })
            }
            composable("studysettings") { StudySettingsScreen(vm, settings, nav) }
            composable("progress") { ProgressScreen(vm, settings, nav) }
            composable("bookmarks") { BookmarksScreen(vm, settings, nav) }
            composable("cards") { CardsScreen(vm, settings, nav) }
            composable("exams") { ExamsScreen(vm, settings, nav) }
            composable("exam/{id}", arguments = listOf(navArgument("id") { type = NavType.StringType })) { e ->
                ExamDetailScreen(vm, settings, nav, Uri.decode(e.arguments?.getString("id") ?: ""))
            }
            composable("settings") { SettingsScreen(vm, settings, nav) }
            composable("sources") { SourcesScreen(vm, settings, nav) }
            composable("soon/{what}", arguments = listOf(navArgument("what") { type = NavType.StringType })) { e ->
                PlaceholderScreen(settings, nav, Uri.decode(e.arguments?.getString("what") ?: ""))
            }
            composable("lexeme/{id}", arguments = listOf(navArgument("id") { type = NavType.StringType })) { e ->
                LexemeScreen(vm, settings, nav, Uri.decode(e.arguments?.getString("id") ?: ""))
            }
            composable("topic/{id}", arguments = listOf(navArgument("id") { type = NavType.StringType })) { e ->
                GrammarTopicScreen(vm, settings, nav, Uri.decode(e.arguments?.getString("id") ?: ""))
            }
        }
    }
}
