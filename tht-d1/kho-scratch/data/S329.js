makeLesson("S329", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Xét"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Thành",
        0
      ],
      [
        "set",
        "Về",
        0
      ],
      [
        "repeat",
        [
          "length",
          "Dãy"
        ],
        [
          [
            "set",
            "Bước",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Dãy"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "Bước"
              ],
              1
            ],
            [
              [
                "add",
                "Thành",
                1
              ]
            ],
            [
              [
                "if",
                [
                  "=",
                  [
                    "var",
                    "Bước"
                  ],
                  2
                ],
                [
                  [
                    "set",
                    "Về",
                    [
                      "var",
                      "Thành"
                    ]
                  ]
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Về"
          ],
          1
        ],
        [
          [
            "send",
            "Đúng"
          ],
          [
            "say",
            "Về ô"
          ]
        ],
        [
          [
            "say",
            "Sai thành"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Thành",
        0
      ],
      [
        "set",
        "Về",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        0,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        0,
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "go",
        -40,
        10
      ],
      [
        "say",
        "Vuốt bóng"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Xét"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Đúng"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      3,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "i",
    "Bước",
    "Thành",
    "Về"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Bước"
  ],
  "bugs": [
    {
      "path": [
        1,
        7
      ],
      "kind": "variable",
      "wrong": [
        "push",
        0,
        "Dãy"
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Thành": 1,
    "Về": 1,
    "list": "0,1,0,2",
    "say": "Về ô",
    "x": -40,
    "startX": -40
  },
  "hint": "Bỏ lần chạm thành:Đổi bước chạm thành từ 1 thành 0.",
  "positions": [
    [
      -40,
      10
    ],
    [
      90,
      20
    ],
    [
      10,
      -24
    ],
    [
      0,
      70
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    48,
    40
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bạn nhỏ. Bóng phải chạm đúng một thành rồi mới về ô.",
    "call": "Ô ghi số lần bóng chạm thành",
    "alt": 4
  }
});
