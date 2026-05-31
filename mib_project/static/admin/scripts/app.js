$(function () {
	"use strict";

	// Load and apply saved theme settings
	const savedTheme = localStorage.getItem('theme-style') || 'light-theme';
	const savedHeaderColor = localStorage.getItem('header-color') || '';
	const savedSidebarColor = localStorage.getItem('sidebar-color') || '';

	if (savedTheme) {
		$('html').attr('class', savedTheme);
		// Sync dark mode icon
		if (savedTheme === 'dark-theme') {
			$(".dark-mode-icon i").attr("class", "bx bx-sun");
		} else {
			$(".dark-mode-icon i").attr("class", "bx bx-moon");
		}
	}

	if (savedHeaderColor) {
		$('html').addClass('color-header ' + savedHeaderColor);
	}

	if (savedSidebarColor) {
		$('html').addClass('color-sidebar ' + savedSidebarColor);
	}

	function saveSettings() {
		const fullClass = $('html').attr('class') || '';
		const classes = fullClass.split(' ');

		let theme = 'light-theme';
		let header = '';
		let sidebar = '';

		classes.forEach(c => {
			if (['light-theme', 'dark-theme', 'semi-dark', 'minimal-theme'].includes(c)) theme = c;
			if (c.startsWith('headercolor')) header = c;
			if (c.startsWith('sidebarcolor')) sidebar = c;
		});

		localStorage.setItem('theme-style', theme);
		localStorage.setItem('header-color', header);
		localStorage.setItem('sidebar-color', sidebar);
	}

	if ($(".app-container").length) {
		new PerfectScrollbar(".app-container");
	}
	if ($(".header-message-list").length) {
		new PerfectScrollbar(".header-message-list");
	}
	if ($(".header-notifications-list").length) {
		new PerfectScrollbar(".header-notifications-list");
	}


	$(".mobile-search-icon").on("click", function () {
		$(".search-bar").addClass("full-search-bar")
	}),

		$(".search-close").on("click", function () {
			$(".search-bar").removeClass("full-search-bar")
		}),

		$(".mobile-toggle-menu").on("click", function () {
			$(".wrapper").addClass("toggled")
		}),




		$(".dark-mode").on("click", function () {

			if ($(".dark-mode-icon i").attr("class") == 'bx bx-sun') {
				$(".dark-mode-icon i").attr("class", "bx bx-moon");
				$("html").attr("class", "light-theme")
			} else {
				$(".dark-mode-icon i").attr("class", "bx bx-sun");
				$("html").attr("class", "dark-theme")
			}
			saveSettings();
		}),


		$(".toggle-icon").click(function () {
			$(".wrapper").hasClass("toggled") ? ($(".wrapper").removeClass("toggled"), $(".sidebar-wrapper").unbind("hover")) : ($(".wrapper").addClass("toggled"), $(".sidebar-wrapper").hover(function () {
				$(".wrapper").addClass("sidebar-hovered")
			}, function () {
				$(".wrapper").removeClass("sidebar-hovered")
			}))
		}),
		$(document).ready(function () {
			$(window).on("scroll", function () {
				$(this).scrollTop() > 300 ? $(".back-to-top").fadeIn() : $(".back-to-top").fadeOut()
			}), $(".back-to-top").on("click", function () {
				return $("html, body").animate({
					scrollTop: 0
				}, 600), !1
			})
		}),

		$(function () {
			for (var e = window.location, o = $(".metismenu li a").filter(function () {
				return this.href == e
			}).addClass("").parent().addClass("mm-active"); o.is("li");) o = o.parent("").addClass("mm-show").parent("").addClass("mm-active")
		}),


		$(function () {
			$("#menu").metisMenu()
		}),

		$(".chat-toggle-btn").on("click", function () {
			$(".chat-wrapper").toggleClass("chat-toggled")
		}), $(".chat-toggle-btn-mobile").on("click", function () {
			$(".chat-wrapper").removeClass("chat-toggled")
		}),


		$(".email-toggle-btn").on("click", function () {
			$(".email-wrapper").toggleClass("email-toggled")
		}), $(".email-toggle-btn-mobile").on("click", function () {
			$(".email-wrapper").removeClass("email-toggled")
		}), $(".compose-mail-btn").on("click", function () {
			$(".compose-mail-popup").show()
		}), $(".compose-mail-close").on("click", function () {
			$(".compose-mail-popup").hide()
		}),


		$(".switcher-btn").on("click", function () {
			$(".switcher-wrapper").toggleClass("switcher-toggled")
		}), $(".close-switcher").on("click", function () {
			$(".switcher-wrapper").removeClass("switcher-toggled")
		}), $("#lightmode").on("click", function () {
			$("html").attr("class", "light-theme");
			saveSettings();
		}), $("#darkmode").on("click", function () {
			$("html").attr("class", "dark-theme");
			saveSettings();
		}), $("#semidark").on("click", function () {
			$("html").attr("class", "semi-dark");
			saveSettings();
		}), $("#minimaltheme").on("click", function () {
			$("html").attr("class", "minimal-theme");
			saveSettings();
		}), $("#headercolor1").on("click", function () {
			$("html").addClass("color-header headercolor1"), $("html").removeClass("headercolor2 headercolor3 headercolor4 headercolor5 headercolor6 headercolor7 headercolor8");
			saveSettings();
		}), $("#headercolor2").on("click", function () {
			$("html").addClass("color-header headercolor2"), $("html").removeClass("headercolor1 headercolor3 headercolor4 headercolor5 headercolor6 headercolor7 headercolor8");
			saveSettings();
		}), $("#headercolor3").on("click", function () {
			$("html").addClass("color-header headercolor3"), $("html").removeClass("headercolor1 headercolor2 headercolor4 headercolor5 headercolor6 headercolor7 headercolor8");
			saveSettings();
		}), $("#headercolor4").on("click", function () {
			$("html").addClass("color-header headercolor4"), $("html").removeClass("headercolor1 headercolor2 headercolor3 headercolor5 headercolor6 headercolor7 headercolor8");
			saveSettings();
		}), $("#headercolor5").on("click", function () {
			$("html").addClass("color-header headercolor5"), $("html").removeClass("headercolor1 headercolor2 headercolor4 headercolor3 headercolor6 headercolor7 headercolor8");
			saveSettings();
		}), $("#headercolor6").on("click", function () {
			$("html").addClass("color-header headercolor6"), $("html").removeClass("headercolor1 headercolor2 headercolor4 headercolor5 headercolor3 headercolor7 headercolor8");
			saveSettings();
		}), $("#headercolor7").on("click", function () {
			$("html").addClass("color-header headercolor7"), $("html").removeClass("headercolor1 headercolor2 headercolor4 headercolor5 headercolor6 headercolor3 headercolor8");
			saveSettings();
		}), $("#headercolor8").on("click", function () {
			$("html").addClass("color-header headercolor8"), $("html").removeClass("headercolor1 headercolor2 headercolor4 headercolor5 headercolor6 headercolor7 headercolor3");
			saveSettings();
		})

	// sidebar colors 
	$('#sidebarcolor1').click(theme1);
	$('#sidebarcolor2').click(theme2);
	$('#sidebarcolor3').click(theme3);
	$('#sidebarcolor4').click(theme4);
	$('#sidebarcolor5').click(theme5);
	$('#sidebarcolor6').click(theme6);
	$('#sidebarcolor7').click(theme7);
	$('#sidebarcolor8').click(theme8);

	function theme1() {
		$('html').attr('class', 'color-sidebar sidebarcolor1');
		saveSettings();
	}

	function theme2() {
		$('html').attr('class', 'color-sidebar sidebarcolor2');
		saveSettings();
	}

	function theme3() {
		$('html').attr('class', 'color-sidebar sidebarcolor3');
		saveSettings();
	}

	function theme4() {
		$('html').attr('class', 'color-sidebar sidebarcolor4');
		saveSettings();
	}

	function theme5() {
		$('html').attr('class', 'color-sidebar sidebarcolor5');
		saveSettings();
	}

	function theme6() {
		$('html').attr('class', 'color-sidebar sidebarcolor6');
		saveSettings();
	}

	function theme7() {
		$('html').attr('class', 'color-sidebar sidebarcolor7');
		saveSettings();
	}

	function theme8() {
		$('html').attr('class', 'color-sidebar sidebarcolor8');
		saveSettings();
	}


});